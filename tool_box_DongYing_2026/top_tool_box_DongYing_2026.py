import sys


from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from tool_box_DongYing_2026_ui import Ui_MainWindow
from create_dxf_border.top_create_dxf_border import SubWindowDxfBorder
from elevation_dat_generation.top_elevation_dat_generation import SubWindowDatGeneration
from xyz_to_dat.top_xyz_to_dat import SubWindowXYZ2Dat
from dat_to_dxf.top_dat_to_dxf import SubWindowDat2Dxf
from longitudinal_profile_generator.top_longitudinal_profile_generator import SubWindowProfileCreate


class TopWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton_create_cad_border.clicked.connect(self.show_create_cad_border)
        self.pushButton_dat_gen.clicked.connect(self.show_elevation_dat_gen)
        self.pushButton_xyz2dat.clicked.connect(self.show_xyz_to_dat)
        self.pushButton_dat2dxf.clicked.connect(self.show_dat_to_dxf)
        self.pushButton_create_profile_dxf.clicked.connect(self.show_create_profile_dxf)

        self.action_info.triggered.connect(self.show_info)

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

    def show_create_cad_border(self):
        self.sub_window_1 = SubWindowDxfBorder()
        self.sub_window_1.show()

    def show_elevation_dat_gen(self):
        self.sub_window_2 = SubWindowDatGeneration()
        self.sub_window_2.show()

    def show_xyz_to_dat(self):
        self.sub_window_3 = SubWindowXYZ2Dat()
        self.sub_window_3.show()

    def show_dat_to_dxf(self):
        self.sub_window_4 = SubWindowDat2Dxf()
        self.sub_window_4.show()

    def show_create_profile_dxf(self):
        self.sub_window_5 = SubWindowProfileCreate()
        self.sub_window_5.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TopWindow()
    window.show()
    sys.exit(app.exec())