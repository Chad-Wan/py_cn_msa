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
    QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(671, 412)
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
        font1.setPointSize(16)
        self.groupBox.setFont(font1)
        self.gridLayout = QGridLayout(self.groupBox)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lineEdit_y_value = QLineEdit(self.groupBox)
        self.lineEdit_y_value.setObjectName(u"lineEdit_y_value")

        self.gridLayout.addWidget(self.lineEdit_y_value, 0, 4, 1, 2)

        self.label_7 = QLabel(self.groupBox)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 6, 0, 1, 1)

        self.lineEdit_output_path = QLineEdit(self.groupBox)
        self.lineEdit_output_path.setObjectName(u"lineEdit_output_path")

        self.gridLayout.addWidget(self.lineEdit_output_path, 6, 1, 1, 4)

        self.lineEdit_x_value = QLineEdit(self.groupBox)
        self.lineEdit_x_value.setObjectName(u"lineEdit_x_value")

        self.gridLayout.addWidget(self.lineEdit_x_value, 0, 1, 1, 2)

        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 0, 3, 1, 1)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 1, 0, 1, 1)

        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.label_8 = QLabel(self.groupBox)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout.addWidget(self.label_8, 7, 0, 1, 1)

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

        self.gridLayout.addWidget(self.pushButton_create_border, 8, 4, 1, 2)

        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 2, 0, 1, 2)

        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 4, 0, 1, 1)

        self.lineEdit_border_name = QLineEdit(self.groupBox)
        self.lineEdit_border_name.setObjectName(u"lineEdit_border_name")

        self.gridLayout.addWidget(self.lineEdit_border_name, 4, 1, 1, 5)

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

        self.gridLayout.addWidget(self.pushButton_browser_to_output_path, 6, 5, 1, 1)

        self.lineEdit_length = QLineEdit(self.groupBox)
        self.lineEdit_length.setObjectName(u"lineEdit_length")

        self.gridLayout.addWidget(self.lineEdit_length, 1, 1, 1, 2)

        self.lineEdit_angle = QLineEdit(self.groupBox)
        self.lineEdit_angle.setObjectName(u"lineEdit_angle")

        self.gridLayout.addWidget(self.lineEdit_angle, 2, 2, 1, 4)

        self.label_6 = QLabel(self.groupBox)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 1, 3, 1, 1)

        self.lineEdit_width = QLineEdit(self.groupBox)
        self.lineEdit_width.setObjectName(u"lineEdit_width")

        self.gridLayout.addWidget(self.lineEdit_width, 1, 4, 1, 2)

        self.label_9 = QLabel(self.groupBox)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout.addWidget(self.label_9, 5, 0, 1, 1)

        self.comboBox_boder_type = QComboBox(self.groupBox)
        self.comboBox_boder_type.setObjectName(u"comboBox_boder_type")

        self.gridLayout.addWidget(self.comboBox_boder_type, 5, 1, 1, 3)

        self.lineEdit_output_file_name = QLineEdit(self.groupBox)
        self.lineEdit_output_file_name.setObjectName(u"lineEdit_output_file_name")

        self.gridLayout.addWidget(self.lineEdit_output_file_name, 7, 1, 1, 4)

        self.gridLayout.setColumnStretch(0, 1)
        self.gridLayout.setColumnStretch(1, 1)
        self.gridLayout.setColumnStretch(2, 1)
        self.gridLayout.setColumnStretch(3, 1)
        self.gridLayout.setColumnStretch(4, 1)
        self.gridLayout.setColumnStretch(5, 1)

        self.verticalLayout.addWidget(self.groupBox)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"\u521b\u5efadxf\u683c\u5f0f\u56fe\u5ed3 by Mr.Wan", None))
        self.pushButton_info.setText(QCoreApplication.translate("Form", u"\u4f7f\u7528\u8bf4\u660e", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u521b\u5efadxf\u56fe\u5ed3\u53ca\u56fe\u793a", None))
        self.lineEdit_y_value.setPlaceholderText(QCoreApplication.translate("Form", u"\u9ad8\u65af\u5750\u6807", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"\u8f93\u51fa\u8def\u5f84:", None))
        self.lineEdit_output_path.setPlaceholderText(QCoreApplication.translate("Form", u"\u53ef\u9009,\u9ed8\u8ba4\u4e3a\u5f53\u524d\u8def\u5f84", None))
        self.lineEdit_x_value.setPlaceholderText(QCoreApplication.translate("Form", u"\u9ad8\u65af\u5750\u6807", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"\u7eb5\u5750\u6807Y:", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u957f\u5ea6(m):", None))
        self.label.setText(QCoreApplication.translate("Form", u"\u6a2a\u5750\u6807X:", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"\u6587\u4ef6\u540d:", None))
        self.pushButton_create_border.setText(QCoreApplication.translate("Form", u"\u521b\u5efa\u56fe\u5ed3", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u65cb\u8f6c\u89d2\u5ea6(\u987a\u65f6\u9488\u4e3a\u6b63):", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"\u56fe\u5ed3\u6807\u9898:", None))
        self.pushButton_browser_to_output_path.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.lineEdit_angle.setPlaceholderText(QCoreApplication.translate("Form", u"\u4e0d\u786e\u5b9a\u89d2\u5ea6\u53ef\u8bbe\u4e3a0,\u7c98\u8d34\u56fe\u5ed3\u65f6\u7edf\u4e00\u65cb\u8f6c", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"\u5bbd\u5ea6(m):", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"\u56fe\u5ed3\u7c7b\u578b:", None))
        self.comboBox_boder_type.setPlaceholderText(QCoreApplication.translate("Form", u"\u8bf7\u9009\u62e9\u56fe\u5ed3\u7c7b\u578b", None))
        self.lineEdit_output_file_name.setPlaceholderText(QCoreApplication.translate("Form", u"\u53ef\u9009,\u9ed8\u8ba4\u4e3a: \u56fe\u5ed3_<\u7c7b\u578b>.dxf", None))
    # retranslateUi

