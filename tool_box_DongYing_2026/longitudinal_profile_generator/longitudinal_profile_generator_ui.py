# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'longitudinal_profile_generator_ui.ui'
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
        Form.resize(571, 329)
        self.gridLayout_2 = QGridLayout(Form)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        font = QFont()
        font.setPointSize(12)
        self.groupBox.setFont(font)
        self.gridLayout = QGridLayout(self.groupBox)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lineEdit_output_path = QLineEdit(self.groupBox)
        self.lineEdit_output_path.setObjectName(u"lineEdit_output_path")

        self.gridLayout.addWidget(self.lineEdit_output_path, 4, 1, 1, 3)

        self.label_7 = QLabel(self.groupBox)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 3, 0, 1, 1)

        self.pushButton_create_duanmiantu = QPushButton(self.groupBox)
        self.pushButton_create_duanmiantu.setObjectName(u"pushButton_create_duanmiantu")
        self.pushButton_create_duanmiantu.setFont(font)
        self.pushButton_create_duanmiantu.setStyleSheet(u"QPushButton {\n"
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

        self.gridLayout.addWidget(self.pushButton_create_duanmiantu, 7, 0, 1, 5)

        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 0, 0, 1, 1)

        self.pushButton_browser_to_haidibiaogao_dat = QPushButton(self.groupBox)
        self.pushButton_browser_to_haidibiaogao_dat.setObjectName(u"pushButton_browser_to_haidibiaogao_dat")
        self.pushButton_browser_to_haidibiaogao_dat.setFont(font)
        self.pushButton_browser_to_haidibiaogao_dat.setStyleSheet(u"QPushButton {\n"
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

        self.gridLayout.addWidget(self.pushButton_browser_to_haidibiaogao_dat, 3, 4, 1, 1)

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

        self.gridLayout.addWidget(self.pushButton_browser_to_output_path, 4, 4, 1, 1)

        self.lineEdit_output_file_name = QLineEdit(self.groupBox)
        self.lineEdit_output_file_name.setObjectName(u"lineEdit_output_file_name")

        self.gridLayout.addWidget(self.lineEdit_output_file_name, 6, 1, 1, 3)

        self.pushButton_browser_to_qianpou_dat = QPushButton(self.groupBox)
        self.pushButton_browser_to_qianpou_dat.setObjectName(u"pushButton_browser_to_qianpou_dat")
        self.pushButton_browser_to_qianpou_dat.setFont(font)
        self.pushButton_browser_to_qianpou_dat.setStyleSheet(u"QPushButton {\n"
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

        self.gridLayout.addWidget(self.pushButton_browser_to_qianpou_dat, 1, 4, 1, 1)

        self.label_9 = QLabel(self.groupBox)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout.addWidget(self.label_9, 4, 0, 1, 1)

        self.comboBox_dat_direction = QComboBox(self.groupBox)
        self.comboBox_dat_direction.setObjectName(u"comboBox_dat_direction")

        self.gridLayout.addWidget(self.comboBox_dat_direction, 0, 1, 1, 4)

        self.label_8 = QLabel(self.groupBox)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout.addWidget(self.label_8, 6, 0, 1, 1)

        self.lineEdit_haidibiaogao_dat_path = QLineEdit(self.groupBox)
        self.lineEdit_haidibiaogao_dat_path.setObjectName(u"lineEdit_haidibiaogao_dat_path")

        self.gridLayout.addWidget(self.lineEdit_haidibiaogao_dat_path, 3, 1, 1, 3)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.lineEdit_qianpou_dat_path = QLineEdit(self.groupBox)
        self.lineEdit_qianpou_dat_path.setObjectName(u"lineEdit_qianpou_dat_path")

        self.gridLayout.addWidget(self.lineEdit_qianpou_dat_path, 1, 1, 1, 3)

        self.label_10 = QLabel(self.groupBox)
        self.label_10.setObjectName(u"label_10")

        self.gridLayout.addWidget(self.label_10, 5, 0, 1, 1)

        self.lineEdit_pic_title = QLineEdit(self.groupBox)
        self.lineEdit_pic_title.setObjectName(u"lineEdit_pic_title")

        self.gridLayout.addWidget(self.lineEdit_pic_title, 5, 1, 1, 3)


        self.gridLayout_2.addWidget(self.groupBox, 0, 0, 1, 1)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"\u751f\u6210\u65ad\u9762\u56fedxf\u6a21\u677f by Mr.Wan", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u751f\u6210\u65ad\u9762\u56fedxf\u6bcd\u7248", None))
        self.lineEdit_output_path.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"\u6d77\u5e95\u6807\u9ad8dat\u6587\u4ef6\uff1a", None))
        self.pushButton_create_duanmiantu.setText(QCoreApplication.translate("Form", u"\u751f\u6210CAD\u5256\u9762\u56fe DXF\u6bcd\u7248", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u9009\u62e9dat\u6807\u9ad8\u65b9\u5411\uff1a", None))
        self.pushButton_browser_to_haidibiaogao_dat.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.pushButton_browser_to_output_path.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.lineEdit_output_file_name.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
        self.pushButton_browser_to_qianpou_dat.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"\u5256\u9762\u56fe\u7684\u8f93\u51fa\u8def\u5f84\uff1a", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"\u8f93\u51fa\u5256\u9762\u56fedxf\u7684\u6587\u4ef6\u540d:", None))
        self.lineEdit_haidibiaogao_dat_path.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u7ba1\u9876\u6807\u9ad8dat\u6587\u4ef6\uff1a", None))
        self.lineEdit_qianpou_dat_path.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"\u56fe\u5e45\u6807\u9898:", None))
        self.lineEdit_pic_title.setText(QCoreApplication.translate("Form", u"\u8bf7\u8f93\u5165\u56fe\u5e45\u6807\u9898", None))
        self.lineEdit_pic_title.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
    # retranslateUi

