from gc import set_debug

from PySide6.QtWidgets import QApplication, QWidget, QFileDialog, QMessageBox
from .longitudinal_profile_generator_ui import Ui_Form
import pandas as pd
import os
from tool_box_DongYing_2026.basic_funcs import (browser_to_folder, browser_to_file,
                                                read_dat_point_file, calc_path_cum_dist_with_height,
                                                draw_polyline_by_mileage_height,
                                                draw_mileage_height_grid_v2, offset_parallel_rect,
                                                import_rotate_and_shift_dxf_to_msp,
                                                get_east_short_edge_north_point, draw_mileage_height_grid,
                                                replace_placeholder_to_temp, label_points_on_rect_edge)
import ezdxf
from pathlib import Path

# 定义Point数据结构

class SubWindowProfileCreate(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton_browser_to_qianpou_dat.clicked.connect(self.browser2qianpou_dat)
        self.pushButton_browser_to_haidibiaogao_dat.clicked.connect(self.browser2haidibiaogao_dat)
        self.pushButton_browser_to_output_path.clicked.connect(self.browser2output_path)
        self.pushButton_create_duanmiantu.clicked.connect(self.create_duanmiantu)

        self.lineEdit_output_file_name.setText("断面图dxf母版")

        self.comboBox_dat_direction.addItems(['朝向海底为负(旧)', '朝向海底为正值'])
        self.comboBox_dat_direction.setCurrentIndex(1)

        # self.lineEdit_qianpou_dat_path.setText("E:/DongYing_demo/管顶标高.dat")
        # self.lineEdit_haidibiaogao_dat_path.setText("E:/DongYing_demo/海底标高.dat")
        # self.lineEdit_output_path.setText("E:/DongYing_demo")


    def browser2qianpou_dat(self):
        file_path = browser_to_file("dat")
        if file_path is not None:
            self.lineEdit_qianpou_dat_path.setText(file_path)

    def browser2haidibiaogao_dat(self):
        file_path = browser_to_file("dat")
        if file_path is not None:
            self.lineEdit_haidibiaogao_dat_path.setText(file_path)

    def browser2output_path(self):
        folder_path = browser_to_folder()
        if folder_path is not None:
            self.lineEdit_output_path.setText(folder_path)

    def create_duanmiantu(self):
        maishen_dat_path = Path(self.lineEdit_qianpou_dat_path.text())
        haidibiaogao_dat_path = Path(self.lineEdit_haidibiaogao_dat_path.text())
        output_folder_path = Path(self.lineEdit_output_path.text())

        output_dxf_name = self.lineEdit_output_file_name.text()

        final_output_path = os.path.join(str(output_folder_path), output_dxf_name.split(".")[0]+'.dxf')

        # 用dat生成dataframe方便后续处理, 对于水深为负的旧dat，数据不变，对于水深为正的新dat，手动改为水深为负。与之前一致
        if self.comboBox_dat_direction.currentIndex() == 1:
            df_maishen, _ = read_dat_point_file(file_path=str(maishen_dat_path), invert_height=True)
            df_haidibiaogao, _ = read_dat_point_file(file_path=str(haidibiaogao_dat_path), invert_height=True)
        else:
            df_maishen, _ = read_dat_point_file(file_path=str(maishen_dat_path), invert_height=False)
            df_haidibiaogao, _ = read_dat_point_file(file_path=str(haidibiaogao_dat_path), invert_height=False)

        # if self.comboBox_dat_direction == '朝向海底为正值':
        #     df_maishen['height'] = df_maishen['height'] * -1
        #     df_haidibiaogao['height'] = df_haidibiaogao['height'] * -1

        # 获取当前点的累计里程和当前点的高程，格式为 `List[List]`：[[point_index, cumulative_dist, height_val], ...]
        maishen_plot_list = calc_path_cum_dist_with_height(df_maishen)
        haidibiaogao_plot_list = calc_path_cum_dist_with_height(df_haidibiaogao)
        # print(maishen_plot_list)

        # 获取纯点阵y轴按照比例尺放大
        factor = 10
        for i in range(len(maishen_plot_list)):
            if maishen_plot_list[i][2] is not None:
                maishen_plot_list[i][2] = maishen_plot_list[i][2] * factor
        for i in range(len(haidibiaogao_plot_list)):
            if haidibiaogao_plot_list[i][2] is not None:
                haidibiaogao_plot_list[i][2] = haidibiaogao_plot_list[i][2] * factor

        # 开始画图
        # dxf画图
        doc = ezdxf.new("R2018")
        # 创建图层
        doc.layers.add(name="Border", color=0)  # 绿色
        # 创建中文支持
        doc.styles.new('宋体', dxfattribs={
            'font': 'SimSun',  # 黑体，确保系统中有此字体
        })
        # 获取模型空间
        msp = doc.modelspace()

        draw_polyline_by_mileage_height(msp=msp, path_list=maishen_plot_list, color=3, line_width=0.5)
        draw_polyline_by_mileage_height(msp=msp, path_list=haidibiaogao_plot_list, color=1, line_width=0.5)

        maishen_plot_list.extend(haidibiaogao_plot_list)
        # print(maishen_plot_list)
        # print(haidibiaogao_plot_list)

        # print(total_plot_list)
        # if self.comboBox_dat_direction == '朝向海底为正值':
        #     x_start, x_end, y_start, y_end = draw_mileage_height_grid_v2(msp=msp,path_list=maishen_plot_list)
        # else:
        #     x_start, x_end, y_start, y_end = draw_mileage_height_grid_v2(msp=msp,path_list=maishen_plot_list)

        x_start, x_end, y_start, y_end = draw_mileage_height_grid(msp=msp, path_list=maishen_plot_list)

        # print(x_start, x_end, y_start, y_end)

        # 算出大图廓坐标
        large_border_height = 400
        dist_from_table_to_large_border = (large_border_height + y_end - y_start) / 2
        large_border_points = offset_parallel_rect(
            rect_verts=[(x_start, y_start), (x_start, y_end), (x_end, y_end), (x_end, y_start)],
            d=dist_from_table_to_large_border
        )
        # 画出大图廓，多段线
        msp.add_lwpolyline(large_border_points, close=True, dxfattribs={'layer': 'Border', 'color': 0})

        # 复制图例到当前文件
        running_in_source_code = False
        if running_in_source_code:
            external_dxf_path = 'E:/zz_temp/断面图图例.dxf'
        else:
            external_dxf_path = './resource/断面图图例.dxf'

        new_dxf = replace_placeholder_to_temp(external_dxf_path, self.lineEdit_pic_title.text())
        import_rotate_and_shift_dxf_to_msp(
            target_msp=msp,
            external_dxf_path=new_dxf,
            rotate_deg=0,
            shift_xy=get_east_short_edge_north_point(large_border_points)
            # shift_xy=(0,0)
        )
        p = Path(new_dxf)
        p.unlink()

        # 复制标题到当前文件
        if running_in_source_code:
            external_dxf_path = 'E:/zz_temp/标题.dxf'
        else:
            external_dxf_path = './resource/标题.dxf'

        title_pt = get_east_short_edge_north_point(large_border_points)
        title_pt = (title_pt[0]/2, title_pt[1]/2)

        new_dxf = replace_placeholder_to_temp(external_dxf_path, self.lineEdit_pic_title.text())
        import_rotate_and_shift_dxf_to_msp(
            target_msp=msp,
            external_dxf_path=new_dxf,
            rotate_deg=0,
            shift_xy=title_pt
        )
        p = Path(new_dxf)
        p.unlink()

        # 复制立管到当前文件
        if running_in_source_code:
            external_dxf_path = 'E:/zz_temp/海管立管.dxf'
        else:
            external_dxf_path = './resource/海管立管.dxf'

        import_rotate_and_shift_dxf_to_msp(
            target_msp=msp,
            external_dxf_path=external_dxf_path,
            rotate_deg=0,
            shift_xy=(x_start, y_start)
        )

        import_rotate_and_shift_dxf_to_msp(
            target_msp=msp,
            external_dxf_path=external_dxf_path,
            rotate_deg=0,
            shift_xy=(haidibiaogao_plot_list[-1][1], y_start)
        )

        # 保存为 DXF 文件
        # doc.saveas("D:/DongYing_demo/profile.dxf")
        doc.saveas(final_output_path)

        QMessageBox.information(
            None,
            "写入完成",
            # "写入完成"
            "写入完成！新文件路径为：\n" + final_output_path
        )
