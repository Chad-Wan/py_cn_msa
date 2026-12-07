
from PySide6.QtWidgets import QApplication, QWidget, QFileDialog, QMessageBox
from .create_dxf_border_ui import Ui_Form
import math
import os
from tool_box_DongYing_2026.basic_funcs import get_rotated_rect_vertices, browser_to_folder, browser_to_file, read_longitudinal_profile_xlsx
from tool_box_DongYing_2026.basic_funcs import min_rotated_bbox_with_margin, scale_similar_rect, grid_intersect_rotated_rect
from tool_box_DongYing_2026.basic_funcs import group_by_x, group_by_y, long_edge_angle_from_east
import ezdxf


class SubWindowDxfBorder(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton_browser_to_output_path.clicked.connect(self.browser_to_output_path)
        self.pushButton_create_border.clicked.connect(self.create_border)
        self.pushButton_info.clicked.connect(self.show_info)
        self.pushButton_browser_to_xlsx.clicked.connect(self.browser_to_xlsx)
        self.comboBox_boder_type.addItems([
            "路由图",
            "水深图"
        ])

    def show_info(self):
        text = '''
        此工具用来生成断面图/路由图/水深图的图廓（矩形），参数说明：
        1. 横坐标/纵坐标：
            在不考虑旋转角度的情况下，矩形图廓左下角的点位置
        2. 长度/宽度：
            在不考虑旋转角度的情况下：
            长度为矩形在x轴上的投影长，
            宽度为矩形在y轴上的投影长
        3. 旋转角度：
            当矩形生成完毕时，以横坐标/纵坐标为中心，顺时针旋转的角度
            当不确定角度为多少时，可以先写0.后续拷贝到dwg文件中后再做旋转
        4. 图廓标题：
            目标图廓中图名（不是生成的dxf文件名），
            比如“CB6G-CB6B海底输油管线路由图”
        5. 图廓类型：
            目前支持 断面图/路由图/水深图
        6. 此工具会自动生成一个dxf格式的文件，
            其中包含一个叫“图廓”的layer，所有的图形，图例，文字都在这一层。
        '''
        QMessageBox.information(
            None,
            "info",
            text
        )

    def browser_to_output_path(self):
        file_folder_path = browser_to_folder()
        if file_folder_path is not None:
            self.lineEdit_output_path.setText(file_folder_path)

    def browser_to_xlsx(self):
        file_path = browser_to_file("xlsx")
        if file_path is not None:
            self.lineEdit_xlsx_path.setText(file_path)

    def create_border(self):
        xlsx_file_path = self.lineEdit_xlsx_path.text()
        if xlsx_file_path is None:
            xlsx_file_path = '.'
        border_title = self.lineEdit_border_title.text()
        border_type = self.comboBox_boder_type.currentText()

        dxf_file_name = self.lineEdit_output_file_name.text()
        if dxf_file_name is None:
            dxf_file_name = "图廓_" + border_type + ".dxf"
        dxf_file_path = os.path.join(xlsx_file_path, dxf_file_name)

        points = []
        # 1. 读取所有路由点,存储为pandas
        df_point_info = read_longitudinal_profile_xlsx(xlsx_file_path, "Sheet1")
        # 2. 所有点提出来，做成[(x0, y0), (x1, y1), ...]形式?????????前七后六吗
        points_with_index = list(zip(df_point_info["point_index"], df_point_info["location_7"],
                                     df_point_info["location_6"], df_point_info['height']))
        for item in points_with_index:
            points.append((item[1], item[2]))
        # 3. 算出带坐标小图廓4角坐标
        small_border_points = min_rotated_bbox_with_margin(points, dist=300)
        # 4. 算出大图廓4角坐标值
        large_border_points = scale_similar_rect(small_border_points, 1.5)
        # 5. 算出高斯投影经纬线与小图廓边长交点
        cross_points_on_small_border = grid_intersect_rotated_rect(small_border_points, 200)

        # dxf画图
        doc = ezdxf.new("R2018")
        # 创建图层
        doc.layers.add(name="Border", color=3)  # 绿色
        # 获取模型空间
        msp = doc.modelspace()
        # 1. 将所有点依次连线，并用多段线画出
        msp.add_lwpolyline(points, close=False, dxfattribs={'layer':'Border', 'color': 3})
        # 2. 画出小图廓，多段线
        msp.add_lwpolyline(small_border_points, close=True, dxfattribs={'layer': 'Border', 'color': 3})
        # 3. 画出大图廓，多段线
        msp.add_lwpolyline(large_border_points, close=True, dxfattribs={'layer': 'Border', 'color': 3})
        # 4. 画出经纬线
        # 画出纬线
        lines = group_by_x(cross_points_on_small_border)
        for line in lines:
            msp.add_lwpolyline(line, close=False, dxfattribs={'layer': 'Border', 'color': 5})
        # 画出经线
        lines = group_by_y(cross_points_on_small_border)
        for line in lines:
            msp.add_lwpolyline(line, close=False, dxfattribs={'layer': 'Border', 'color': 5})
        # 5. 算出长边与x轴正方向夹角
        angle = long_edge_angle_from_east(small_border_points)
        self.label_angle.setText(str(angle))


        # 保存为 DXF 文件
        doc.saveas("E:/zz_temp/my_drawing.dxf")










    def create_border_xx(self):
        data_valid = True
        x_value, temp = conv_str2float(self.lineEdit_x_value.text())
        data_valid = data_valid and temp

        y_value, temp = conv_str2float(self.lineEdit_y_value.text())
        data_valid = data_valid and temp

        length, temp = conv_str2float(self.lineEdit_length.text())
        data_valid = data_valid and temp

        width, temp = conv_str2float(self.lineEdit_width.text())
        data_valid = data_valid and temp

        angle, temp = conv_str2float(self.lineEdit_angle.text())
        data_valid = data_valid and temp

        if not data_valid:
            QMessageBox.information(
                None,
                "输入数据有误",
                "输入数据有误,请仔细检查输入数据！")
            return

        # all data collected and valid, start to build dxf
        # 计算图廓所在矩形的四个顶点坐标
        points = get_rotated_rect_vertices(x_value, y_value, length, width, angle)

        # 创建一个新的 DXF 文档（R2018版本）
        doc = ezdxf.new("R2018")
        # 创建图廓图层
        doc.layers.add(name="图廓", color=3)  # 绿色
        # 获取模型空间
        msp = doc.modelspace()
        # 画出一个矩形, 图层为"图廓",线形为LWPOLYLINE
        msp.add_lwpolyline(points, close=True, dxfattribs={'color': 1, 'layer': '0'})  # 绿色矩形

        # 判断图廓类型是否为空 -> border_type
        border_type = self.comboBox_boder_type.currentText()
        if border_type == "":
            QMessageBox.information(
                None,
                "输入数据有误",
                "图廓类型有误！")
            return
        # 判断路径是否非法,路径是否不存在 -> target_folder
        target_folder = self.lineEdit_output_path.text()
        if target_folder == "":
            target_folder = os.getcwd()
        elif not os.path.exists(target_folder):
            QMessageBox.information(
                None,
                "输入数据有误",
                "输出路径非法！请重新输入"
            )
            return
        else:
            pass
        # 判断是否有文件名 -> target_file_name
        if self.lineEdit_output_file_name.text() != "":
            target_file_name = self.lineEdit_output_file_name.text().replace(".dxf", "") + ".dxf"
        else:
            target_file_name = "图廓_" + border_type + ".dxf"

        # 最终的输出文件为:
        final_dxf = os.path.join(target_folder, target_file_name)

        # TODO: 此处还应该根据target_type添加注释部分图形

        # 保存为 DXF 文件
        doc.saveas(final_dxf)





