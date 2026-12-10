from PySide6.QtWidgets import QApplication, QWidget, QFileDialog, QMessageBox
from .dat_to_dxf_ui import Ui_Form
import pandas as pd
import os
from tool_box_DongYing_2026.basic_funcs import browser_to_folder, browser_to_file, read_dat_point_file
import ezdxf
from pathlib import Path





class SubWindowDat2Dxf(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton_browser2dat_file.clicked.connect(self.browser2dat_file)
        self.pushButton_browser2output_folder.clicked.connect(self.browser2output_folder)
        self.pushButton_start_conv.clicked.connect(self.start_conv)


    def browser2dat_file(self):
        file_path = browser_to_file("dat")
        if file_path is not None:
            self.lineEdit_dat_file_path.setText(file_path)

    def browser2output_folder(self):
        folder_path = browser_to_folder()
        if folder_path is not None:
            self.lineEdit_dxf_output_folder.setText(folder_path)

    def start_conv(self):
        dat_file_path = Path(self.lineEdit_dat_file_path.text())
        dxf_file_name = dat_file_path.stem
        dxf_file_path = os.path.join(self.lineEdit_dxf_output_folder.text(), dxf_file_name + ".dxf")

        points = []
        # 1. 读取所有路由点,存储为pandas
        df_point_info, bad_cnt = read_dat_point_file(
            file_path=str(dat_file_path),
            max_bad_lines=20
        )
        # 2. 所有点提出来，做成[(x0, y0), (x1, y1), ...]形式?????????前七后六吗
        points_with_index = list(
            zip(
                df_point_info["point_index"], df_point_info["location_6"],
                df_point_info["location_7"], df_point_info['height']
            )
        )
        for item in points_with_index:
            points.append((item[1], item[2]))

        # dxf画图
        doc = ezdxf.new("R2018")
        # 创建图层
        doc.layers.add(name="PipeLine")
        # 获取模型空间
        msp = doc.modelspace()
        # 1. 将所有点依次连线，并用多段线画出
        msp.add_lwpolyline(points, close=False, dxfattribs={'layer':'PipeLine', 'color': 0})
        # 2. 存储
        doc.saveas(dxf_file_path)

        QMessageBox.information(
            None,
            "写入完成",
            "写入完成！新文件路径为：\n" + dxf_file_path
        )
