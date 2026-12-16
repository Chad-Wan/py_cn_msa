from PySide6.QtWidgets import QApplication, QWidget, QFileDialog, QMessageBox
from .elevation_dat_generation_ui import Ui_Form
import math
import os
from tool_box_DongYing_2026.basic_funcs import browser_to_folder, browser_to_file, merge_submarine_and_pipeline_elevation, create_elevation_dat
import ezdxf
from pathlib import Path
import pandas as pd


class SubWindowDatGeneration(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton_browser2xlsx.clicked.connect(self.browser2xlsx)
        self.pushButton_browser2dat.clicked.connect(self.browser2dat)
        self.pushButton_browser2outputfolder.clicked.connect(self.browser2outputfolder)
        self.pushButton_start_generation.clicked.connect(self.start_generation)

        self.comboBox_xlsx_direction.addItems(["水深为正", "水深为负（旧）"])
        self.comboBox_dat_direction.addItems(["埋藏为正值", "埋藏为负值（旧）"])

        self.comboBox_xlsx_direction.setCurrentIndex(0)
        self.comboBox_dat_direction.setCurrentIndex(0)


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
        xlsx_file_path = Path(self.lineEdit_xlsx_path.text())
        related_elevation_dat_path = Path(self.lineEdit_dat_path.text())
        output_folder_path = Path(self.lineEdit_output_path.text())

        # 列名
        # ['point_index', 'location_7_total', 'location_6_total', 'height_total',
        #                 'location_7_pipeline_related', 'location_6_pipeline_related',
        #                 'pipeline_height_related',
        #                 'sea_bed_abs', 'pipe_top_abs']

        if self.comboBox_xlsx_direction.currentIndex() == 0:
            xlsx_invert = True
        else:
            xlsx_invert = False

        if self.comboBox_dat_direction.currentIndex() == 0:
            dat_invert = True
        else:
            dat_invert = False


        df = merge_submarine_and_pipeline_elevation(xlsx_file_path=str(xlsx_file_path), xlsx_sheet_name="Sheet1",
            pipeline_related_elevation_file=str(related_elevation_dat_path),
            xlsx_invert=xlsx_invert,
            dat_invert=dat_invert
        )

        with pd.option_context('display.max_columns', None):
            print(df)

        # 海底标高
        output_path = os.path.join(str(output_folder_path), "海底标高.dat")
        df2 = df[["point_index", "location_7_total", "location_6_total", "sea_bed_abs"]]
        df2["sea_bed_abs"] = df2["sea_bed_abs"] * -1
        df2.columns = ["point_index", "location_7", "location_6", "height"]
        create_elevation_dat(df2, output_path)

        # 管顶标高
        output_path = os.path.join(str(output_folder_path), "管顶标高.dat")
        # 正确写法
        df2 = df[["point_index", "location_7_pipeline_related", "location_6_pipeline_related", "pipe_top_abs"]]
        df2["pipe_top_abs"] = df2["pipe_top_abs"] * -1
        df2.columns = ["point_index", "location_7", "location_6", "height"]
        create_elevation_dat(df2, output_path)

        QMessageBox.information(
            None,
            "完成",
            "处理完成！")
