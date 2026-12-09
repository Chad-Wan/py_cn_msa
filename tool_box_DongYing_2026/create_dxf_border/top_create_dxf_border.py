
from PySide6.QtWidgets import QApplication, QWidget, QFileDialog, QMessageBox
from .create_dxf_border_ui import Ui_Form
import math
import os
from tool_box_DongYing_2026.basic_funcs import browser_to_file, browser_to_folder, read_dat_point_file
from tool_box_DongYing_2026.basic_funcs import min_rotated_bbox_with_margin, scale_similar_rect, grid_intersect_rotated_rect
from tool_box_DongYing_2026.basic_funcs import group_by_x, group_by_y, long_edge_angle_from_east, label_points_on_rect_edge, offset_parallel_rect
from tool_box_DongYing_2026.basic_funcs import sample_polyline_by_distance_with_mileage, find_north_long_edge_and_inner_parallel_line
from tool_box_DongYing_2026.basic_funcs import perpendicular_foot_point, add_rotated_text, build_polyline_segments_from_points, transform_msp
import ezdxf
from ezdxf.math import Vec2


class SubWindowDxfBorder(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton_browser_to_output_path.clicked.connect(self.browser_to_output_path)
        self.pushButton_create_border.clicked.connect(self.create_border)
        self.pushButton_info.clicked.connect(self.show_info)
        self.pushButton_browser_to_dat.clicked.connect(self.browser_to_dat)

    def show_info(self):
        text = '''
hi，
请参考“管缆工具箱说明书.pdf”。
或者直接喊我。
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

    def browser_to_dat(self):
        file_path = browser_to_file('dat')
        if file_path is not None:
            self.lineEdit_qianpou_dat_path.setText(file_path)

    def create_border(self):

        dat_file_path = self.lineEdit_qianpou_dat_path.text()


        dxf_file_name = self.lineEdit_output_file_name.text()
        if dxf_file_name == "":
            dxf_file_name = "水深路由母版.dxf"

        output_folder = self.lineEdit_output_path.text()
        if os.path.exists(output_folder):
            dxf_file_path = os.path.join(output_folder, dxf_file_name)
        else:
            dxf_file_path = os.path.join('.', dxf_file_name)

        points = []
        # 1. 读取所有路由点,存储为pandas
        df_point_info, bad_cnt = read_dat_point_file(file_path=dat_file_path, max_bad_lines=20)
        # 2. 所有点提出来，做成[(x0, y0), (x1, y1), ...]形式?????????前七后六吗
        points_with_index = list(zip(df_point_info["point_index"], df_point_info["location_6"],
                                     df_point_info["location_7"], df_point_info['height']))
        for item in points_with_index:
            points.append((item[1], item[2]))
        # 3. 算出带坐标小图廓4角坐标,当前设置任意一点距小图廓边线间距不小于300,可配置'configure_placeholder'
        small_border_points = min_rotated_bbox_with_margin(points, dist=300)
        # 4. 算出"双眼皮"的中图廓,与小图廓边缘相距20,可配置'configure_placeholder'
        middle_border_points = offset_parallel_rect(small_border_points, d=20)
        # 5. 算出大图廓4角坐标值,使得大图廓与小图廓相似.当前大图廓与小图廓边线相距离200,可配置'configure_placeholder'
        large_border_points = offset_parallel_rect(small_border_points, d=200)
        # 6. 算出高斯投影经纬线与小图廓边长交点,当前网格间距为200.可配置'configure_placeholder'
        cross_points_on_small_border = grid_intersect_rotated_rect(small_border_points, 200)
        # 7. 算出里程点,从起点开始按固定里程间隔采样点位，强制带上终点.当前距离设置为200,可配置'configure_placeholder'
        points_by_distance = sample_polyline_by_distance_with_mileage(points, distance=200)

        # dxf画图
        doc = ezdxf.new("R2018")
        # 创建图层
        doc.layers.add(name="Border", color=3)  # 绿色
        # 获取模型空间
        msp = doc.modelspace()
        # 1. 将所有点依次连线，并用多段线画出
        # msp.add_lwpolyline(points, close=False, dxfattribs={'layer':'Border', 'color': 3})
        # 1.1 将所有点依次连线，并用多段线画出，对于裸露和悬空的管线做加粗处理
        groups = build_polyline_segments_from_points(point_list=points_with_index, h_threshold=0.5)
        for g in groups:
            if g['type'] == 'thin':
                msp.add_lwpolyline(g['vertices'], close=False, dxfattribs={'layer': 'Border', 'color': 3})
            if g['type'] == 'thick':
                msp.add_lwpolyline(g['vertices'], close=False, dxfattribs={'layer': 'Border', 'color': 2})
            if g['type'] == 'super_thick':
                msp.add_lwpolyline(g['vertices'], close=False, dxfattribs={'layer': 'Border', 'color': 1})
        # 2. 画出小图廓与中图廓，多段线
        msp.add_lwpolyline(small_border_points, close=True, dxfattribs={'layer': 'Border', 'color': 3})
        msp.add_lwpolyline(middle_border_points, close=True, dxfattribs={'layer': 'Border', 'color': 3})
        # 3. 画出大图廓，多段线
        msp.add_lwpolyline(large_border_points, close=True, dxfattribs={'layer': 'Border', 'color': 3})
        # 4. 画出经纬线
        # 画出纬线,并标注
        lines = group_by_x(cross_points_on_small_border)
        for line in lines:
            msp.add_lwpolyline(line, close=False, dxfattribs={'layer': 'Border', 'color': 5})
            if len(line) > 1:
                label_points_on_rect_edge(msp, small_border_points, line, offset_dist=5, text_height=5, enable_x=True)

        # 画出经线,并标注
        lines = group_by_y(cross_points_on_small_border)
        for line in lines:
            msp.add_lwpolyline(line, close=False, dxfattribs={'layer': 'Border', 'color': 5})
            if len(line) > 1:
                label_points_on_rect_edge(msp, small_border_points, line, offset_dist=5, text_height=5, enable_y=True)
        # 5. 算出长边与x轴正方向夹角
        angle = long_edge_angle_from_east(small_border_points)
        self.lineEdit_angle.setText(str(angle))
        # 6. 将上一segment的第7步中,里程点用圆圈画出来
        for item in points_by_distance:
            # 当前小圆标记直径设为1,可配置'configure_placeholder'
            msp.add_circle(item[0], radius=5, dxfattribs={"layer": 'Border', 'color': 2})
        # 7. 画出里程点到线段A的垂线,线段A满足平行于图廓长边,且位于图廓内部,与北侧的长边距离为150,可配置'configure_placeholder'
        # print(small_border_points)
        line_a_p0, line_a_p1 = find_north_long_edge_and_inner_parallel_line(small_border_points, distance=150)
        for item in points_by_distance:
            # 求每个里程点相对长边平行线的垂足
            perpendicular_foot_point_xy = perpendicular_foot_point(line_a_p0, line_a_p1, item[0])
            # 连接里程点和垂足
            msp.add_lwpolyline([item[0], perpendicular_foot_point_xy], close=False, dxfattribs={'layer': 'Border', 'color': 2})
            # 在垂足上写字,并旋转到与长边平行
            text_obj = add_rotated_text(msp=msp,insert_pt=perpendicular_foot_point_xy, text_str="K0+" + str(round(item[1],1)), angle_deg=angle)

        # 8. 下条函数负责把图形摆正，当前为注释状态
        # transform_msp(msp, angle)


        # 保存为 DXF 文件
        doc.saveas(dxf_file_path)













