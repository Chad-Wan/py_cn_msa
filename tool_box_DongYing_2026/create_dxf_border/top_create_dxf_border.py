
from PySide6.QtWidgets import QApplication, QWidget, QFileDialog, QMessageBox
from .create_dxf_border_ui import Ui_Form
import math
import os
from tool_box_DongYing_2026.basic_funcs import get_rotated_rect_vertices, browser_to_folder
import ezdxf

def tell_if_float(value):
    try:
        tmp = float(value)
        return True
    except ValueError:
        return False

def conv_str2float(input_str: str):
    if tell_if_float(input_str):
        return float(input_str), True
    else:
        return None, False


class SubWindowDxfBorder(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton_browser_to_output_path.clicked.connect(self.browser_to_output_path)
        self.pushButton_create_border.clicked.connect(self.create_border)
        self.comboBox_boder_type.addItems([
            "断面图",
            "路由图",
            "水深图"
        ])

    def browser_to_output_path(self):
        file_folder_path = browser_to_folder()
        if file_folder_path is not None:
            self.lineEdit_output_path.setText(file_folder_path)

    def create_border(self):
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





