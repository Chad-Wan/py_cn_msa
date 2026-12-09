from PySide6.QtWidgets import QApplication, QWidget, QFileDialog, QMessageBox
from .XYZ_to_DAT_ui import Ui_Form
import pandas as pd
import os
from tool_box_DongYing_2026.basic_funcs import browser_to_folder, browser_to_file, read_mixed_coord_txt, write_xyz_by_flag, write_xyz_to_dat
import ezdxf


class SubWindowXYZ2Dat(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.pushButton_browser_to_xyz.clicked.connect(self.browser2xyz)
        self.pushButton_browser_to_output_folder.clicked.connect(self.browser2output_folder)
        self.pushButton_conv2dat.clicked.connect(self.conv2dat)
        self.pushButton_6first.clicked.connect(self.conv6first)
        self.pushButton_7first.clicked.connect(self.conv7first)

        self.comboBox_enable_invert.addItems(['否', '是'])
        self.comboBox_enable_invert.setCurrentIndex(0)

        self.comboBox_add_index.addItems(['否', '是'])
        self.comboBox_add_index.setCurrentIndex(0)

    def browser2xyz(self):
        file_path = browser_to_file("xyz")
        if file_path is not None:
            self.lineEdit_xyz_path.setText(file_path)

    def browser2output_folder(self):
        file_folder_path = browser_to_folder()
        if file_folder_path is not None:
            self.lineEdit_output_folder.setText(file_folder_path)

    def conv6first(self):
        xyz_path = self.lineEdit_xyz_path.text()
        file_path = os.path.join(self.lineEdit_output_folder.text(), xyz_path.split("\\")[-1].split(".")[0] + "_new.xyz")

        # 偏移量获取，北7东6原则
        north_offset = float(self.lineEdit_offset_7.text())
        east_offset = float(self.lineEdit_offset_6.text())
        z_offset = float(self.lineEdit_offset_z.text())

        if self.comboBox_enable_invert.currentText() == "否":
            inv_z = False
        else:
            inv_z = True

        if self.comboBox_add_index.currentText() == '否':
            with_index = False
        else:
            with_index = True

        df, flag, bad = read_mixed_coord_txt(file_path=xyz_path, max_bad_lines=5)

        # 偏移量处理
        print(df)
        if flag == "6first":
            df['col1'] = df['col1'] + east_offset
            df['col2'] = df['col2'] + north_offset
            df['value'] = df['value'] + z_offset
        else:
            df['col1'] = df['col1'] + north_offset
            df['col2'] = df['col2'] + east_offset
            df['value'] = df['value'] + z_offset

        if inv_z:
            df['value'] = 0 - df['value']

        if flag not in ("6first", "7first"):
            raise ValueError('flag 只能是 "6first" 或 "7first"')
        req_cols = {"col1", "col2", "value"}
        if not req_cols.issubset(df.columns):
            raise KeyError(f"df 缺少必要列，需要：{req_cols}")

        lines = []

        for _, row in df.iterrows():
            c1 = row["col1"]
            c1 = f"{c1:.2f}"
            c2 = row["col2"]
            c2 = f"{c2:.2f}"
            val = row["value"]

            if pd.isna(val):
                val = "-"
            else:
                val = float(val)
                val = f"{val:.2f}"

            if flag == "6first":
                # 6位在前：col1，col2，value
                lines.append(c1 + ' ' + c2 + ' ' + str(val) + '\n')
            else:
                # 7位在前：交换两个坐标顺序输出 col2，col1，value
                lines.append(c2 + ' ' + c1 + ' ' + str(val) + '\n')

        f = open(file_path, "w", encoding='utf-8')
        f.writelines(lines)
        f.close()

        QMessageBox.information(
            None,
            "写入完成",
            "写入完成！新文件路径为：" + file_path
        )

    def conv7first(self):
        xyz_path = self.lineEdit_xyz_path.text()
        file_path = os.path.join(
            self.lineEdit_output_folder.text(),
            xyz_path.split("\\")[-1].split(".")[0] + "_new.xyz"
        )

        # 偏移量获取，北7东6原则
        north_offset = float(self.lineEdit_offset_7.text())
        east_offset = float(self.lineEdit_offset_6.text())
        z_offset = float(self.lineEdit_offset_z.text())

        if self.comboBox_enable_invert.currentText() == "否":
            inv_z = False
        else:
            inv_z = True

        if self.comboBox_add_index.currentText() == '否':
            with_index = False
        else:
            with_index = True

        df, flag, bad = read_mixed_coord_txt(file_path=xyz_path, max_bad_lines=5)

        # 偏移量处理
        print(df)
        if flag == "6first":
            df['col1'] = df['col1'] + east_offset
            df['col2'] = df['col2'] + north_offset
            df['value'] = df['value'] + z_offset
        else:
            df['col1'] = df['col1'] + north_offset
            df['col2'] = df['col2'] + east_offset
            df['value'] = df['value'] + z_offset

        if inv_z:
            df['value'] = 0 - df['value']

        if flag not in ("6first", "7first"):
            raise ValueError('flag 只能是 "6first" 或 "7first"')
        req_cols = {"col1", "col2", "value"}
        if not req_cols.issubset(df.columns):
            raise KeyError(f"df 缺少必要列，需要：{req_cols}")

        lines = []

        for _, row in df.iterrows():
            c1 = row["col1"]
            c1 = f"{c1:.2f}"
            c2 = row["col2"]
            c2 = f"{c2:.2f}"
            val = row["value"]

            if pd.isna(val):
                val = "-"
            else:
                val = float(val)
                val = f"{val:.2f}"

            if flag == "6first":
                # 6位在前：col1，col2，value
                lines.append(c2 + ' ' + c1 + ' ' + str(val) + '\n')
            else:
                # 7位在前：交换两个坐标顺序输出 col2，col1，value
                lines.append(c1 + ' ' + c2 + ' ' + str(val) + '\n')

        f = open(file_path, "w", encoding='utf-8')
        f.writelines(lines)
        f.close()

        QMessageBox.information(
            None,
            "写入完成",
            "写入完成！新文件路径为：" + file_path
        )

    def conv2dat(self):
        xyz_path = self.lineEdit_xyz_path.text()
        # 偏移量获取，北7东6原则
        north_offset = float(self.lineEdit_offset_7.text())
        east_offset = float(self.lineEdit_offset_6.text())
        z_offset = float(self.lineEdit_offset_z.text())

        if self.comboBox_enable_invert.currentText() == "否":
            inv_z = False
        else:
            inv_z = True

        if self.comboBox_add_index.currentText() == '否':
            with_index = False
        else:
            with_index = True

        df, flag, bad = read_mixed_coord_txt(file_path=xyz_path, max_bad_lines=5)

        # 偏移量处理
        print(df)
        if flag == "6first":
            df['col1'] = df['col1'] + east_offset
            df['col2'] = df['col2'] + north_offset
            df['value'] = df['value'] + z_offset
        else:
            df['col1'] = df['col1'] + north_offset
            df['col2'] = df['col2'] + east_offset
            df['value'] = df['value'] + z_offset

        if inv_z:
            df['value'] = 0 - df['value']

        file_path = os.path.join(self.lineEdit_output_folder.text(), xyz_path.split("\\")[-1].split(".")[0] + ".dat")
        # print(file_path)

        write_xyz_to_dat(
            df=df,
            out_path=file_path,
            flag=flag,
            with_index=with_index)

        QMessageBox.information(
            None,
            "写入完成",
            "写入完成！新文件路径为：" + file_path
        )

