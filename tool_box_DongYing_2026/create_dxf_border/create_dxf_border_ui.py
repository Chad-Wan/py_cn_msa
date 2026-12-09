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
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(568, 342)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.pushButton_info = QPushButton(Form)
        self.pushButton_info.setObjectName(u"pushButton_info")
        font = QFont()
        font.setPointSize(10)
        self.pushButton_info.setFont(font)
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

        self.verticalLayout.addWidget(self.pushButton_info)

        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        font1 = QFont()
        font1.setPointSize(12)
        self.groupBox.setFont(font1)
        self.gridLayout = QGridLayout(self.groupBox)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lineEdit_angle = QLineEdit(self.groupBox)
        self.lineEdit_angle.setObjectName(u"lineEdit_angle")

        self.gridLayout.addWidget(self.lineEdit_angle, 5, 2, 1, 1)

        self.pushButton_browser_to_dat = QPushButton(self.groupBox)
        self.pushButton_browser_to_dat.setObjectName(u"pushButton_browser_to_dat")
        self.pushButton_browser_to_dat.setFont(font1)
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

        self.lineEdit_qianpou_dat_path = QLineEdit(self.groupBox)
        self.lineEdit_qianpou_dat_path.setObjectName(u"lineEdit_qianpou_dat_path")

        self.gridLayout.addWidget(self.lineEdit_qianpou_dat_path, 0, 1, 1, 3)

        self.label_7 = QLabel(self.groupBox)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 2, 0, 1, 1)

        self.pushButton_browser_to_output_path = QPushButton(self.groupBox)
        self.pushButton_browser_to_output_path.setObjectName(u"pushButton_browser_to_output_path")
        self.pushButton_browser_to_output_path.setFont(font1)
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

        self.pushButton_create_border = QPushButton(self.groupBox)
        self.pushButton_create_border.setObjectName(u"pushButton_create_border")
        self.pushButton_create_border.setFont(font1)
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

        self.gridLayout.addWidget(self.pushButton_create_border, 4, 2, 1, 3)

        self.lineEdit_output_file_name = QLineEdit(self.groupBox)
        self.lineEdit_output_file_name.setObjectName(u"lineEdit_output_file_name")

        self.gridLayout.addWidget(self.lineEdit_output_file_name, 3, 1, 1, 3)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 0, 0, 1, 1)

        self.lineEdit_output_path = QLineEdit(self.groupBox)
        self.lineEdit_output_path.setObjectName(u"lineEdit_output_path")

        self.gridLayout.addWidget(self.lineEdit_output_path, 2, 1, 1, 3)

        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 5, 0, 1, 2)

        self.label_8 = QLabel(self.groupBox)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout.addWidget(self.label_8, 3, 0, 1, 1)


        self.verticalLayout.addWidget(self.groupBox)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"\u751f\u6210\u6c34\u6df1\u56fe/\u8def\u7531\u56fe\u6bcd\u7248 by Mr.Wan", None))
        self.pushButton_info.setText(QCoreApplication.translate("Form", u"\u4f7f\u7528\u8bf4\u660e", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u751f\u6210\u6c34\u6df1\u56fe/\u8def\u7531\u56fedxf\u6bcd\u7248", None))
        self.pushButton_browser_to_dat.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.lineEdit_qianpou_dat_path.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"\u8f93\u51fa\u8def\u5f84:", None))
        self.pushButton_browser_to_output_path.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.pushButton_create_border.setText(QCoreApplication.translate("Form", u"\u521b\u5efaCAD DXF", None))
        self.lineEdit_output_file_name.setPlaceholderText(QCoreApplication.translate("Form", u"\u53ef\u9009,\u9ed8\u8ba4\u4e3a: \u6c34\u6df1\u8def\u7531\u6bcd\u7248.dxf", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u7ba1\u7f06\u57cb\u6df1dat\u6587\u4ef6\uff1a", None))
        self.lineEdit_output_path.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u751f\u6210\u56fe\u5ed3\u7684\u65cb\u8f6c\u89d2\u5ea6(\u9006\u65f6\u9488\u4e3a\u6b63)\u4e3a:", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"\u6587\u4ef6\u540d:", None))
    # retranslateUi

