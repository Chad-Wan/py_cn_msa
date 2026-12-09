import sys


from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from tool_box_DongYing_2026_ui import Ui_MainWindow
from create_dxf_border.top_create_dxf_border import SubWindowDxfBorder
from elevation_dat_generation.top_elevation_dat_generation import SubWindowDatGeneration
from xyz_to_dat.top_xyz_to_dat import SubWindowXYZ2Dat

from field_collection_record_sheet.top_field_collection_recording_sheet_export import FC_RecordWindow
from caris_time_converter.top_caris_time_converter import SubWindowTimeConverter
from dxf_analysis_and_create.top_dxf_analysis_and_creation import SubWindowDxfRW

class TopWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # self.pushButton_hvf_editor.clicked.connect(self.show_hvf_editor)
        self.pushButton_create_cad_border.clicked.connect(self.show_create_cad_border)
        self.pushButton_dat_gen.clicked.connect(self.show_elevation_dat_gen)
        self.pushButton_xyz2dat.clicked.connect(self.show_xyz_to_dat)




    def show_create_cad_border(self):
        self.sub_window_1 = SubWindowDxfBorder()
        self.sub_window_1.show()

    def show_elevation_dat_gen(self):
        self.sub_window_2 = SubWindowDatGeneration()
        self.sub_window_2.show()

    def show_xyz_to_dat(self):
        self.sub_window_3 = SubWindowXYZ2Dat()
        self.sub_window_3.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TopWindow()
    window.show()
    sys.exit(app.exec())