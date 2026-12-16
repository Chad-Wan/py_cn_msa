# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'create_dxf_border_ui.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QGroupBox,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(657, 489)
        self.gridLayout_3 = QGridLayout(Form)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.groupBox_3 = QGroupBox(Form)
        self.groupBox_3.setObjectName(u"groupBox_3")
        font = QFont()
        font.setPointSize(12)
        self.groupBox_3.setFont(font)
        self.gridLayout_4 = QGridLayout(self.groupBox_3)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.label_6 = QLabel(self.groupBox_3)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout_4.addWidget(self.label_6, 3, 0, 1, 1)

        self.label_10 = QLabel(self.groupBox_3)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout_4.addWidget(self.label_10, 1, 0, 1, 1)

        self.lineEdit_F = QLineEdit(self.groupBox_3)
        self.lineEdit_F.setObjectName(u"lineEdit_F")

        self.gridLayout_4.addWidget(self.lineEdit_F, 3, 1, 1, 1)

        self.lineEdit_D = QLineEdit(self.groupBox_3)
        self.lineEdit_D.setObjectName(u"lineEdit_D")

        self.gridLayout_4.addWidget(self.lineEdit_D, 1, 1, 1, 1)

        self.label_11 = QLabel(self.groupBox_3)
        self.label_11.setObjectName(u"label_11")

        self.gridLayout_4.addWidget(self.label_11, 2, 0, 1, 1)

        self.lineEdit_E = QLineEdit(self.groupBox_3)
        self.lineEdit_E.setObjectName(u"lineEdit_E")

        self.gridLayout_4.addWidget(self.lineEdit_E, 2, 1, 1, 1)


        self.gridLayout_3.addWidget(self.groupBox_3, 1, 1, 1, 1)

        self.pushButton_info = QPushButton(Form)
        self.pushButton_info.setObjectName(u"pushButton_info")
        font1 = QFont()
        font1.setPointSize(10)
        self.pushButton_info.setFont(font1)
        self.pushButton_info.setStyleSheet(u"QPushButton {\n"
"    background-color: rgb(220,220,220);\n"
"    color: #222222;\n"
"    border: 1px solid rgb(140,140,140);\n"
"    padding: 4px;\n"
"    border-radius: 4px;  /* \u5706\u89d2\uff0c0=\u76f4\u89d2 */\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgb(230,230,230);\n"
"    border:1px solid rgb(100,100,100); /* hover\u65f6\u8fb9\u6846\u53d8\u6df1 */\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgb(200,200,200);\n"
"    border:1px solid rgb(70,70,70);\n"
"}")

        self.gridLayout_3.addWidget(self.pushButton_info, 0, 0, 1, 1)

        self.groupBox_2 = QGroupBox(Form)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setFont(font)
        self.gridLayout_2 = QGridLayout(self.groupBox_2)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label_5 = QLabel(self.groupBox_2)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout_2.addWidget(self.label_5, 3, 0, 1, 1)

        self.label = QLabel(self.groupBox_2)
        self.label.setObjectName(u"label")

        self.gridLayout_2.addWidget(self.label, 1, 0, 1, 1)

        self.lineEdit_C = QLineEdit(self.groupBox_2)
        self.lineEdit_C.setObjectName(u"lineEdit_C")

        self.gridLayout_2.addWidget(self.lineEdit_C, 3, 1, 1, 1)

        self.lineEdit_A = QLineEdit(self.groupBox_2)
        self.lineEdit_A.setObjectName(u"lineEdit_A")

        self.gridLayout_2.addWidget(self.lineEdit_A, 1, 1, 1, 1)

        self.label_4 = QLabel(self.groupBox_2)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout_2.addWidget(self.label_4, 2, 0, 1, 1)

        self.lineEdit_B = QLineEdit(self.groupBox_2)
        self.lineEdit_B.setObjectName(u"lineEdit_B")

        self.gridLayout_2.addWidget(self.lineEdit_B, 2, 1, 1, 1)


        self.gridLayout_3.addWidget(self.groupBox_2, 1, 0, 1, 1)

        self.groupBox_4 = QGroupBox(Form)
        self.groupBox_4.setObjectName(u"groupBox_4")
        self.groupBox_4.setFont(font)
        self.gridLayout_5 = QGridLayout(self.groupBox_4)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.label_12 = QLabel(self.groupBox_4)
        self.label_12.setObjectName(u"label_12")

        self.gridLayout_5.addWidget(self.label_12, 1, 0, 1, 1)

        self.label_13 = QLabel(self.groupBox_4)
        self.label_13.setObjectName(u"label_13")

        self.gridLayout_5.addWidget(self.label_13, 3, 0, 1, 1)

        self.lineEdit_G = QLineEdit(self.groupBox_4)
        self.lineEdit_G.setObjectName(u"lineEdit_G")

        self.gridLayout_5.addWidget(self.lineEdit_G, 1, 1, 1, 1)

        self.comboBox_display_marker = QComboBox(self.groupBox_4)
        self.comboBox_display_marker.setObjectName(u"comboBox_display_marker")

        self.gridLayout_5.addWidget(self.comboBox_display_marker, 3, 1, 1, 1)

        self.label_14 = QLabel(self.groupBox_4)
        self.label_14.setObjectName(u"label_14")

        self.gridLayout_5.addWidget(self.label_14, 2, 0, 1, 1)

        self.comboBox_bury_direction = QComboBox(self.groupBox_4)
        self.comboBox_bury_direction.setObjectName(u"comboBox_bury_direction")

        self.gridLayout_5.addWidget(self.comboBox_bury_direction, 2, 1, 1, 1)


        self.gridLayout_3.addWidget(self.groupBox_4, 1, 2, 1, 1)

        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setFont(font)
        self.gridLayout = QGridLayout(self.groupBox)
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 0, 0, 1, 1)

        self.pushButton_create_border = QPushButton(self.groupBox)
        self.pushButton_create_border.setObjectName(u"pushButton_create_border")
        self.pushButton_create_border.setFont(font)
        self.pushButton_create_border.setStyleSheet(u"QPushButton {\n"
"    background-color: rgb(220,220,220);\n"
"    color: #222222;\n"
"    border: 1px solid rgb(140,140,140);\n"
"    padding: 4px;\n"
"    border-radius: 4px;  /* \u5706\u89d2\uff0c0=\u76f4\u89d2 */\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgb(230,230,230);\n"
"    border:1px solid rgb(100,100,100); /* hover\u65f6\u8fb9\u6846\u53d8\u6df1 */\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgb(200,200,200);\n"
"    border:1px solid rgb(70,70,70);\n"
"}")

        self.gridLayout.addWidget(self.pushButton_create_border, 5, 0, 1, 5)

        self.pushButton_browser_to_dat = QPushButton(self.groupBox)
        self.pushButton_browser_to_dat.setObjectName(u"pushButton_browser_to_dat")
        self.pushButton_browser_to_dat.setFont(font)
        self.pushButton_browser_to_dat.setStyleSheet(u"QPushButton {\n"
"    background-color: rgb(220,220,220);\n"
"    color: #222222;\n"
"    border: 1px solid rgb(140,140,140);\n"
"    padding: 4px;\n"
"    border-radius: 4px;  /* \u5706\u89d2\uff0c0=\u76f4\u89d2 */\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgb(230,230,230);\n"
"    border:1px solid rgb(100,100,100); /* hover\u65f6\u8fb9\u6846\u53d8\u6df1 */\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgb(200,200,200);\n"
"    border:1px solid rgb(70,70,70);\n"
"}")

        self.gridLayout.addWidget(self.pushButton_browser_to_dat, 0, 4, 1, 1)

        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 6, 0, 1, 2)

        self.lineEdit_output_path = QLineEdit(self.groupBox)
        self.lineEdit_output_path.setObjectName(u"lineEdit_output_path")

        self.gridLayout.addWidget(self.lineEdit_output_path, 2, 1, 1, 3)

        self.lineEdit_qianpou_dat_path = QLineEdit(self.groupBox)
        self.lineEdit_qianpou_dat_path.setObjectName(u"lineEdit_qianpou_dat_path")

        self.gridLayout.addWidget(self.lineEdit_qianpou_dat_path, 0, 1, 1, 3)

        self.label_7 = QLabel(self.groupBox)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 2, 0, 1, 1)

        self.pushButton_browser_to_output_path = QPushButton(self.groupBox)
        self.pushButton_browser_to_output_path.setObjectName(u"pushButton_browser_to_output_path")
        self.pushButton_browser_to_output_path.setFont(font)
        self.pushButton_browser_to_output_path.setStyleSheet(u"QPushButton {\n"
"    background-color: rgb(220,220,220);\n"
"    color: #222222;\n"
"    border: 1px solid rgb(140,140,140);\n"
"    padding: 4px;\n"
"    border-radius: 4px;  /* \u5706\u89d2\uff0c0=\u76f4\u89d2 */\n"
"}\n"
"QPushButton:hover {\n"
"    background-color: rgb(230,230,230);\n"
"    border:1px solid rgb(100,100,100); /* hover\u65f6\u8fb9\u6846\u53d8\u6df1 */\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgb(200,200,200);\n"
"    border:1px solid rgb(70,70,70);\n"
"}")

        self.gridLayout.addWidget(self.pushButton_browser_to_output_path, 2, 4, 1, 1)

        self.lineEdit_output_file_name = QLineEdit(self.groupBox)
        self.lineEdit_output_file_name.setObjectName(u"lineEdit_output_file_name")

        self.gridLayout.addWidget(self.lineEdit_output_file_name, 4, 1, 1, 3)

        self.label_8 = QLabel(self.groupBox)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout.addWidget(self.label_8, 4, 0, 1, 1)

        self.lineEdit_angle = QLineEdit(self.groupBox)
        self.lineEdit_angle.setObjectName(u"lineEdit_angle")

        self.gridLayout.addWidget(self.lineEdit_angle, 6, 2, 1, 1)

        self.label_9 = QLabel(self.groupBox)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout.addWidget(self.label_9, 3, 0, 1, 1)

        self.lineEdit_pic_title = QLineEdit(self.groupBox)
        self.lineEdit_pic_title.setObjectName(u"lineEdit_pic_title")

        self.gridLayout.addWidget(self.lineEdit_pic_title, 3, 1, 1, 3)


        self.gridLayout_3.addWidget(self.groupBox, 2, 0, 1, 3)

        self.gridLayout_3.setColumnStretch(0, 1)
        self.gridLayout_3.setColumnStretch(1, 1)
        self.gridLayout_3.setColumnStretch(2, 1)

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"\u751f\u6210\u6c34\u6df1\u56fe/\u8def\u7531\u56fe\u6bcd\u7248 by Mr.Wan", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("Form", u"\u7ba1\u7ebf\u6807\u8bb0\u914d\u7f6e(\u7c73)", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"\u6807\u8bb0\u7ebf\u7f16\u53f7\u5b57\u53f7", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"\u5ef6\u7ba1\u7ebf\u6807\u8bb0\u95f4\u8ddd", None))
        self.lineEdit_F.setText(QCoreApplication.translate("Form", u"4", None))
        self.lineEdit_D.setText(QCoreApplication.translate("Form", u"200", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"\u6807\u8bb0\u7ebf\u5e73\u5747\u957f\u5ea6", None))
        self.lineEdit_E.setText(QCoreApplication.translate("Form", u"150", None))
        self.pushButton_info.setText(QCoreApplication.translate("Form", u"\u4f7f\u7528\u8bf4\u660e", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("Form", u"\u56fe\u5ed3\u914d\u7f6e(\u7c73)", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"\u7ecf\u7eac\u7ebf\u7f51\u683c\u8fb9\u957f", None))
        self.label.setText(QCoreApplication.translate("Form", u"\u5c0f\u56fe\u5ed3\u70b9\u8fb9\u8ddd", None))
        self.lineEdit_C.setText(QCoreApplication.translate("Form", u"200", None))
        self.lineEdit_A.setText(QCoreApplication.translate("Form", u"250", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"\u5927\u56fe\u5ed3\u77ed\u8fb9\u5bbd\u5ea6", None))
        self.lineEdit_B.setText(QCoreApplication.translate("Form", u"848", None))
        self.groupBox_4.setTitle(QCoreApplication.translate("Form", u"\u7ba1\u7ebf\u914d\u7f6e(\u7c73)", None))
        self.label_12.setText(QCoreApplication.translate("Form", u"\u7ba1\u7ebf\u76f4\u5f84", None))
        self.label_13.setText(QCoreApplication.translate("Form", u"\u663e\u793a\u6807\u53f7\n"
"\u65b9\u4fbf\u68c0\u67e5", None))
        self.lineEdit_G.setText(QCoreApplication.translate("Form", u"0.5", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"\u57cb\u6df1\u65b9\u5411", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u751f\u6210\u6c34\u6df1\u56fe/\u8def\u7531\u56fedxf\u6bcd\u7248", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u7ba1\u7f06\u57cb\u6df1dat\u6587\u4ef6\uff1a", None))
        self.pushButton_create_border.setText(QCoreApplication.translate("Form", u"\u521b\u5efaCAD DXF\u6bcd\u7248", None))
        self.pushButton_browser_to_dat.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u751f\u6210\u56fe\u5ed3\u7684\u65cb\u8f6c\u89d2\u5ea6(\u9006\u65f6\u9488\u4e3a\u6b63)\u4e3a:", None))
        self.lineEdit_output_path.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
        self.lineEdit_qianpou_dat_path.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"\u8f93\u51fa\u8def\u5f84:", None))
        self.pushButton_browser_to_output_path.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.lineEdit_output_file_name.setPlaceholderText(QCoreApplication.translate("Form", u"\u53ef\u9009,\u9ed8\u8ba4\u4e3a: \u6c34\u6df1\u8def\u7531\u6bcd\u7248.dxf", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"\u6587\u4ef6\u540d:", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"\u56fe\u5e45\u540d\u79f0:", None))
        self.lineEdit_pic_title.setText(QCoreApplication.translate("Form", u"\u8bf7\u586b\u5199\u56fe\u5e45\u540d\u79f0", None))
        self.lineEdit_pic_title.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
    # retranslateUi

