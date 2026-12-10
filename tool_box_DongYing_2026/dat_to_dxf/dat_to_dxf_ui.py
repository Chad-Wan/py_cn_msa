# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'dat_to_dxf_ui.ui'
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
    QLineEdit, QPushButton, QSizePolicy, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(498, 232)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.groupBox_2 = QGroupBox(Form)
        self.groupBox_2.setObjectName(u"groupBox_2")
        font = QFont()
        font.setPointSize(12)
        self.groupBox_2.setFont(font)
        self.gridLayout_2 = QGridLayout(self.groupBox_2)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label = QLabel(self.groupBox_2)
        self.label.setObjectName(u"label")

        self.gridLayout_2.addWidget(self.label, 0, 0, 1, 1)

        self.label_2 = QLabel(self.groupBox_2)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout_2.addWidget(self.label_2, 1, 0, 1, 1)

        self.pushButton_browser2dat_file = QPushButton(self.groupBox_2)
        self.pushButton_browser2dat_file.setObjectName(u"pushButton_browser2dat_file")
        self.pushButton_browser2dat_file.setStyleSheet(u"QPushButton {\n"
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

        self.gridLayout_2.addWidget(self.pushButton_browser2dat_file, 0, 2, 1, 1)

        self.lineEdit_dxf_output_folder = QLineEdit(self.groupBox_2)
        self.lineEdit_dxf_output_folder.setObjectName(u"lineEdit_dxf_output_folder")

        self.gridLayout_2.addWidget(self.lineEdit_dxf_output_folder, 1, 1, 1, 1)

        self.lineEdit_dat_file_path = QLineEdit(self.groupBox_2)
        self.lineEdit_dat_file_path.setObjectName(u"lineEdit_dat_file_path")

        self.gridLayout_2.addWidget(self.lineEdit_dat_file_path, 0, 1, 1, 1)

        self.pushButton_browser2output_folder = QPushButton(self.groupBox_2)
        self.pushButton_browser2output_folder.setObjectName(u"pushButton_browser2output_folder")
        self.pushButton_browser2output_folder.setStyleSheet(u"QPushButton {\n"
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

        self.gridLayout_2.addWidget(self.pushButton_browser2output_folder, 1, 2, 1, 1)

        self.pushButton_start_conv = QPushButton(self.groupBox_2)
        self.pushButton_start_conv.setObjectName(u"pushButton_start_conv")
        self.pushButton_start_conv.setStyleSheet(u"QPushButton {\n"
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

        self.gridLayout_2.addWidget(self.pushButton_start_conv, 2, 2, 1, 1)


        self.gridLayout.addWidget(self.groupBox_2, 0, 0, 1, 1)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"\u4ecedat\u751f\u6210dxf by Mr.Wan", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("Form", u"\u4ecedat\u6587\u4ef6\u4e2d\u63d0\u53d6\u5750\u6807\uff0cdxf\u4e2d\u751f\u6210\u7ebf", None))
        self.label.setText(QCoreApplication.translate("Form", u"dat\u6587\u4ef6\u8def\u5f84\uff1a", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"dxf\u8f93\u51fa\u8def\u5f84\uff1a", None))
        self.pushButton_browser2dat_file.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.pushButton_browser2output_folder.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.pushButton_start_conv.setText(QCoreApplication.translate("Form", u"\u5f00\u59cb\u8f6c\u6362", None))
    # retranslateUi

