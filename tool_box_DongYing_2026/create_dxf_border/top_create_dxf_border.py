from gc import set_debug

from PySide6.QtWidgets import QApplication, QWidget, QFileDialog, QMessageBox
from .create_dxf_border_ui import Ui_Form
import math
import os
from tool_box_DongYing_2026.basic_funcs import browser_to_file, browser_to_folder, read_dat_point_file
from tool_box_DongYing_2026.basic_funcs import min_rotated_bbox_with_margin, scale_similar_rect, grid_intersect_rotated_rect, replace_placeholder_to_temp
from tool_box_DongYing_2026.basic_funcs import group_by_x, group_by_y, long_edge_angle_from_east, label_points_on_rect_edge, offset_parallel_rect
from tool_box_DongYing_2026.basic_funcs import sample_polyline_by_distance_with_mileage, find_north_long_edge_and_inner_parallel_line
from tool_box_DongYing_2026.basic_funcs import perpendicular_foot_point, add_rotated_text, build_polyline_segments_from_points_up2negative, build_polyline_segments_from_points_up2positive, transform_msp, draw_normal_at_polyline_points
from tool_box_DongYing_2026.basic_funcs import rect_short_edge_length, label_points_index_and_height, import_rotate_and_shift_dxf_to_msp, get_east_short_edge_north_point, get_west_short_edge_north_point
import ezdxf
from ezdxf.math import Vec2
from pathlib import Path

class SubWindowDxfBorder(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton_browser_to_output_path.clicked.connect(self.browser_to_output_path)
        self.pushButton_create_border.clicked.connect(self.create_border)
        self.pushButton_info.clicked.connect(self.show_info)
        self.pushButton_browser_to_dat.clicked.connect(self.browser_to_dat)
        self.comboBox_display_marker.addItems(['否', '是'])
        self.comboBox_bury_direction.addItems(['埋藏为负值(旧)', '埋藏为正值'])

        # 初始化dxf生成配置
        # 小图廓点边间距 300,控件名:lineEdit_A
        self.dist_dot2small_border = 250
        # 大图廓短边宽度 848,控件名:lineEdit_B
        self.length_of_big_border_short_edge = 848
        # 经纬线网格间距 200.控件名:lineEdit_C
        self.dist_of_lon_lat_mesh_edge = 200

        # 延管线标记间距 200, 控件名: lineEdit_D
        self.dist_between_markers = 200
        # 标记线平均长度 150, 控件名: lineEdit_E （一般为小图廓点边距一半）
        self.length_of_marker_line = 150
        # 标记线编号字号   4, 控件名: lineEdit_F
        self.marker_height = 4

        # 管线直径       0.5, 控件名: lineEdit_G
        self.pipeline_diameter = 0.5
        # 是否标出点号水深,方便做检查,默认为否
        self.comboBox_display_marker.setCurrentIndex(0)

        # 设置dat相对埋深的正负号
        self.comboBox_bury_direction.setCurrentIndex(1)

        # 图幅名称
        self.pic_name = ''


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

    def update_configurations(self):
        # 小图廓点边间距 300,控件名:lineEdit_A
        self.dist_dot2small_border = float(self.lineEdit_A.text())
        # 大图廓短边宽度 848,控件名:lineEdit_B
        self.length_of_big_border_short_edge = float(self.lineEdit_B.text())
        # 经纬线网格间距 200.控件名:lineEdit_C
        self.dist_of_lon_lat_mesh_edge = float(self.lineEdit_C.text())

        # 延管线标记间距 200, 控件名: lineEdit_D
        self.dist_between_markers = float(self.lineEdit_D.text())
        # 标记线平均长度 150, 控件名: lineEdit_E （一般为小图廓点边距一半）
        self.length_of_marker_line = float(self.lineEdit_E.text())
        # 标记线编号字号   4, 控件名: lineEdit_F
        self.marker_height = int(self.lineEdit_F.text())

        # 管线直径       0.5, 控件名: lineEdit_G
        self.pipeline_diameter = float(self.lineEdit_G.text())

        # 图幅名称
        self.pic_name = self.lineEdit_pic_title.text()



    def browser_to_output_path(self):
        file_folder_path = browser_to_folder()
        if file_folder_path is not None:
            self.lineEdit_output_path.setText(file_folder_path)

    def browser_to_dat(self):
        file_path = browser_to_file('dat')
        if file_path is not None:
            self.lineEdit_qianpou_dat_path.setText(file_path)

    def create_border(self):
        self.update_configurations()

        dat_file_path = Path(self.lineEdit_qianpou_dat_path.text())

        dxf_file_name = self.lineEdit_output_file_name.text()
        if dxf_file_name == "":
            dxf_file_name = "水深路由母版.dxf"
        else:
            dxf_file_name = dxf_file_name.replace(".dxf", "") + ".dxf"



        output_folder = self.lineEdit_output_path.text()
        if os.path.exists(output_folder):
            dxf_file_path = output_folder + '/' + dxf_file_name
        else:
            QMessageBox.information(
                None,
                "错误",
                "输出路径有误!"
            )
            return

        points = []
        # 1. 读取所有路由点,存储为pandas
        df_point_info, bad_cnt = read_dat_point_file(file_path=str(dat_file_path), max_bad_lines=20)
        if self.comboBox_bury_direction.currentText() == '埋藏为正值':
            df_point_info['height'] = df_point_info['height'] * -1

        print(df_point_info)

        # 2. 所有点提出来，做成[(x0, y0), (x1, y1), ...]形式?????????前七后六吗
        points_with_index = list(zip(df_point_info["point_index"], df_point_info["location_6"],
                                     df_point_info["location_7"], df_point_info['height']))
        for item in points_with_index:
            points.append((item[1], item[2]))
        # 3. 算出带坐标小图廓4角坐标,当前设置任意一点距小图廓边线间距不小于300,可配置'configure_placeholder'-A
        small_border_points = min_rotated_bbox_with_margin(points, dist=self.dist_dot2small_border)
        # 4. 算出"双眼皮"的中图廓,与小图廓边缘相距20,可配置'configure_placeholder'-B
        middle_border_points = offset_parallel_rect(small_border_points, d=20)

        # 5. 算出大图廓4角坐标值,使得大图廓边长等于self.length_of_big_border_short_edge.可配置'configure_placeholder'-C
        dist_middle2large = (self.length_of_big_border_short_edge - rect_short_edge_length(middle_border_points)) / 2
        large_border_points = offset_parallel_rect(middle_border_points, d=dist_middle2large)
        # 6. 算出高斯投影经纬线与小图廓边长交点,当前网格间距为200.可配置'configure_placeholder'-D
        cross_points_on_small_border = grid_intersect_rotated_rect(small_border_points, d=self.dist_of_lon_lat_mesh_edge)
        # 7. 算出里程点,从起点开始按固定里程间隔采样点位，强制带上终点.当前距离设置为200,可配置'configure_placeholder'-E
        # 注意下面函数的返回值为`list[tuple[Point, float]]`：列表内每一项为 (坐标点, 累计里程)，包含起点、间隔采样点、终点
        points_by_distance = sample_polyline_by_distance_with_mileage(points, distance=self.dist_between_markers)
        # 提取出完整的里程点序列，格式为`list[Point]` 其中Point为`tuple[float, float]`
        points_by_distance_pure = []
        for item in points_by_distance:
            points_by_distance_pure.append(item[0])

        # dxf画图
        doc = ezdxf.new("R2018")
        # 创建图层
        doc.layers.add(name="Border", color=0)  # 绿色
        # 获取模型空间
        msp = doc.modelspace()
        # 1. 将所有点依次连线，并用多段线画出
        # msp.add_lwpolyline(points, close=False, dxfattribs={'layer':'Border', 'color': 0})
        # 1.1 将所有点依次连线，并用多段线画出，对于裸露和悬空的管线做加粗处理，当前设定管子粗度为0.5，可配置'configure_placeholder'-F
        # print(type(self.pipeline_diameter))

        if self.comboBox_bury_direction.currentText() == '埋藏为正值':
            groups = build_polyline_segments_from_points_up2positive(point_list=points_with_index, h_threshold=self.pipeline_diameter, invert_height=True)
        else:
            groups = build_polyline_segments_from_points_up2positive(point_list=points_with_index, h_threshold=self.pipeline_diameter, invert_height=False)

        for g in groups:
            if g['type'] == 'thin':
                msp.add_lwpolyline(g['vertices'], close=False, dxfattribs={'layer': 'Border', 'color': 3})
            if g['type'] == 'thick':
                msp.add_lwpolyline(g['vertices'], close=False, dxfattribs={'layer': 'Border', 'color': 2})
            if g['type'] == 'super_thick':
                msp.add_lwpolyline(g['vertices'], close=False, dxfattribs={'layer': 'Border', 'color': 1})
        # 如果需要标出点号水深做检查,执行以下命令,并且画出小圆圈
        if self.comboBox_display_marker.currentText() == '是':
            if self.comboBox_bury_direction.currentText() == "埋藏为正值":
                label_points_index_and_height(msp=msp, points_with_index=points_with_index, invert_height=True)
            else:
                label_points_index_and_height(msp=msp, points_with_index=points_with_index, invert_height=False)

            for item in points:
                msp.add_circle(item, radius=0.3, dxfattribs={"layer": 'Border', 'color': 0})
        # 2. 画出小图廓与中图廓，多段线
        msp.add_lwpolyline(small_border_points, close=True, dxfattribs={'layer': 'Border', 'color': 0})
        msp.add_lwpolyline(middle_border_points, close=True, dxfattribs={'layer': 'Border', 'color': 0})
        # 3. 画出大图廓，多段线
        msp.add_lwpolyline(large_border_points, close=True, dxfattribs={'layer': 'Border', 'color': 0})
        # 4. 画出经纬线
        # 画出纬线,并标注,经纬线字号，当前配置offset为5，字高为5，可配置'configure_placeholder'-G
        lines = group_by_x(cross_points_on_small_border)
        for line in lines:
            msp.add_lwpolyline(line, close=False, dxfattribs={'layer': 'Border', 'color': 0})
            if len(line) > 1:
                label_points_on_rect_edge(msp, small_border_points, line, offset_dist=5, text_height=5, enable_x=True)

        # 画出经线,并标注
        lines = group_by_y(cross_points_on_small_border)
        for line in lines:
            msp.add_lwpolyline(line, close=False, dxfattribs={'layer': 'Border', 'color': 0})
            if len(line) > 1:
                label_points_on_rect_edge(msp, small_border_points, line, offset_dist=5, text_height=5, enable_y=True)
        # 5. 算出长边与x轴正方向夹角
        angle = long_edge_angle_from_east(small_border_points)
        self.lineEdit_angle.setText(str(angle))
        # # 6. 将上一segment的第7步中,里程点用圆圈画出来
        # for item in points_by_distance:
        #     # 当前小圆标记直径设为1,可配置'configure_placeholder'
        #     msp.add_circle(item[0], radius=5, dxfattribs={"layer": 'Border', 'color': 0})
        # 6.1（升级款） 将上一segment的第7步中,里程点用长度为10的法线画出来(在V1.1中取消里程点的法线方向)
        # draw_normal_at_polyline_points(msp=msp, poly_pts=points, points=points_by_distance_pure,eps=0.1)
        # 7. 画出里程点到线段A的垂线,线段A满足平行于图廓长边,且位于图廓内部,与北侧的长边距离为150,可配置'configure_placeholder'-H
        # print(small_border_points)
        dist = rect_short_edge_length(small_border_points)/2 - self.length_of_marker_line
        if dist <= 0:
            QMessageBox.information(
                None,
                "输入数据有误",
                "标记线终点将超出图廓,请重新输入标记线长度.\n"
            )
            return
        line_a_p0, line_a_p1 = find_north_long_edge_and_inner_parallel_line(small_border_points, distance=dist)
        for item in points_by_distance:
            # 求每个里程点相对长边平行线的垂足
            perpendicular_foot_point_xy = perpendicular_foot_point(line_a_p0, line_a_p1, item[0])
            # 连接里程点和垂足
            msp.add_lwpolyline([item[0], perpendicular_foot_point_xy], close=False, dxfattribs={'layer': 'Border', 'color': 3})
            # 在垂足上写字,并旋转到与长边平行,标号目前是4号，可配置'configure_placeholder'-I
            kilo_num = item[1]//1000
            remainder = item[1] - kilo_num*1000
            text_obj = add_rotated_text(
                msp=msp,
                insert_pt=perpendicular_foot_point_xy,
                text_str="K" + str(int(kilo_num)) + '+' + str(round(remainder,1)),
                angle_deg=angle,
                height=self.marker_height)

        # 8. 下条函数负责把图形摆正,并把图形移动回原点
        # transform_msp(msp, angle)

        # 9. 调入图例和指北针
        rotation_valid = True
        # 计算指北针旋转角度
        if angle<90:
            rotate_angle = angle
        elif 90 < angle < 180:
            rotate_angle = angle-180
        else:
            rotate_angle = angle
            rotation_valid = False
            QMessageBox.information(
                None,
                "警告",
                "原生图廓角度为90度,\n在数学上旋转方向不是唯一解,请手动添加指北针和图例!"
            )

        if rotation_valid:
            # print(large_border_points)
            pt0_east_on_large_border = get_east_short_edge_north_point(large_border_points)
            pt1_east_on_middle_border = get_east_short_edge_north_point(middle_border_points)
            target_point = ((pt0_east_on_large_border[0]+pt1_east_on_middle_border[0])/2, (pt0_east_on_large_border[1]+pt1_east_on_middle_border[1])/2)

            running_in_source_code = False
            # running_in_source_code = False
            if running_in_source_code:
                # north_pointer = 'C:/Users/wan/Documents/DongYing_proj/software/指北针.dxf'
                # pic_demo = 'C:/Users/wan/Documents/DongYing_proj/software/水深路由图例.dxf'
                # title_demo = 'C:/Users/wan/Documents/DongYing_proj/software/标题.dxf'

                north_pointer = 'E:/管缆工具箱V1.7/resource/指北针.dxf'
                pic_demo = 'E:/管缆工具箱V1.7/resource/水深路由图例.dxf'
                title_demo = 'E:/管缆工具箱V1.7/resource/标题.dxf'
            else:
                north_pointer = './resource/指北针.dxf'
                pic_demo = './resource/水深路由图例.dxf'
                title_demo = './resource/标题.dxf'

            # =======================调试用代码============================
            import_rotate_and_shift_dxf_to_msp(
                target_msp=msp,
                external_dxf_path=north_pointer,
                rotate_deg=0,
                shift_xy=target_point
            )

            new_dxf = replace_placeholder_to_temp(pic_demo, self.pic_name)
            import_rotate_and_shift_dxf_to_msp(
                target_msp=msp,
                external_dxf_path=new_dxf,
                rotate_deg=rotate_angle,
                shift_xy=pt0_east_on_large_border
            )
            p = Path(new_dxf)
            p.unlink()


            # =======================调试用代码============================

            # 添加小图廓上方标题
            pt0_west_on_large_border = get_west_short_edge_north_point(large_border_points)
            pt1_west_on_middle_border = get_west_short_edge_north_point(middle_border_points)
            # 计算小图廓上方标题中心位置
            title_center_point = (
                (pt0_east_on_large_border[0] + pt1_east_on_middle_border[0] + pt0_west_on_large_border[0] + pt1_west_on_middle_border[0]) / 4,
                (pt0_east_on_large_border[1] + pt1_east_on_middle_border[1] + pt0_west_on_large_border[1] + pt1_west_on_middle_border[1]) / 4
            )

            new_dxf = replace_placeholder_to_temp(title_demo, self.pic_name)
            import_rotate_and_shift_dxf_to_msp(
                target_msp=msp,
                external_dxf_path=new_dxf,
                rotate_deg=rotate_angle,
                shift_xy=title_center_point
            )
            p = Path(new_dxf)
            p.unlink()


        # 保存为 DXF 文件
        doc.saveas(dxf_file_path)

        QMessageBox.information(
            None,
            "写入完成",
            "写入完成！新文件路径为：\n" + dxf_file_path
        )













