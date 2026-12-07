from PySide6.QtWidgets import QApplication, QWidget, QFileDialog, QMessageBox
from .elevation_dat_generation_ui import Ui_Form
import math
import os
from tool_box_DongYing_2026.basic_funcs import browser_to_folder, browser_to_file, merge_submarine_and_pipeline_elevation, create_elevation_dat
import ezdxf


class SubWindowDatGeneration(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton_browser2xlsx.clicked.connect(self.browser2xlsx)
        self.pushButton_browser2dat.clicked.connect(self.browser2dat)
        self.pushButton_browser2outputfolder.clicked.connect(self.browser2outputfolder)
        self.pushButton_start_generation.clicked.connect(self.start_generation)

    def browser2xlsx(self):
        file_path = browser_to_file("xlsx")
        if file_path is not None:
            self.lineEdit_xlsx_path.setText(file_path)

    def browser2dat(self):
        file_path = browser_to_file("dat")
        if file_path is not None:
            self.lineEdit_dat_path.setText(file_path)

    def browser2outputfolder(self):
        file_folder_path = browser_to_folder()
        if file_folder_path is not None:
            self.lineEdit_output_path.setText(file_folder_path)

    def start_generation(self):
        xlsx_file_path = self.lineEdit_xlsx_path.text()
        related_elevation_dat_path = self.lineEdit_dat_path.text()
        output_folder_path = self.lineEdit_output_path.text()

        df = merge_submarine_and_pipeline_elevation(xlsx_file_path, "Sheet1", related_elevation_dat_path)

        # 海底标高
        output_path = os.path.join(output_folder_path, "海底标高.dat")
        create_elevation_dat(
            df[["point_index", "location_7", "location_6", "height"]],
            output_path)

        # 管顶标高
        output_path = os.path.join(output_folder_path, "管顶标高.dat")
        # 正确写法
        df2 = df[["point_index", "location_7_pipeline", "location_6_pipeline", "pipeline_abs_height"]]
        df2.columns = ["point_index", "location_7", "location_6", "height"]
        create_elevation_dat(df2, output_path)

        QMessageBox.information(
            None,
            "完成",
            "处理完成！")
