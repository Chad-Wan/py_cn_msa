from PySide6.QtWidgets import QApplication, QWidget, QFileDialog, QMessageBox
from .longitudinal_profile_generator_ui import Ui_Form
import pandas as pd
import os
from tool_box_DongYing_2026.basic_funcs import (browser_to_folder, browser_to_file,
    read_dat_point_file, calc_path_cum_dist_with_height, draw_polyline_by_mileage_height,
    draw_mileage_height_grid)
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

        # self.lineEdit_qianpou_dat_path.setText("D:/27-CB1G-CB25A输油海管/过程文件/管顶标高.dat")
        # self.lineEdit_haidibiaogao_dat_path.setText("D:/27-CB1G-CB25A输油海管/过程文件/海底标高.dat")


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

        # 用dat生成dataframe方便后续处理
        df_maishen, _ = read_dat_point_file(str(maishen_dat_path))
        df_haidibiaogao, _ = read_dat_point_file(str(haidibiaogao_dat_path))

        # 获取当前点的累计里程和当前点的高程，格式为 `List[List]`：[[point_index, cumulative_dist, height_val], ...]
        maishen_plot_list = calc_path_cum_dist_with_height(df_maishen)
        haidibiaogao_plot_list = calc_path_cum_dist_with_height(df_haidibiaogao)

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
        # 获取模型空间
        msp = doc.modelspace()

        draw_polyline_by_mileage_height(msp=msp, path_list=maishen_plot_list, color=3, line_width=0.5)
        draw_polyline_by_mileage_height(msp=msp, path_list=haidibiaogao_plot_list, color=1, line_width=0.5)

        maishen_plot_list.extend(haidibiaogao_plot_list)
        # print(maishen_plot_list)
        # print(haidibiaogao_plot_list)

        # print(total_plot_list)
        draw_mileage_height_grid(msp=msp,path_list=maishen_plot_list)

        # 保存为 DXF 文件
        # doc.saveas("D:/DongYing_demo/profile.dxf")
        doc.saveas(final_output_path)

        QMessageBox.information(
            None,
            "写入完成",
            # "写入完成"
            "写入完成！新文件路径为：\n" + final_output_path
        )
