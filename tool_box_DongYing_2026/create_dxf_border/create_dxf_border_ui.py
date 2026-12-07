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
        Form.resize(719, 398)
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

        self.gridLayout.addWidget(self.pushButton_browser_to_output_path, 5, 5, 1, 1)

        self.lineEdit_output_path = QLineEdit(self.groupBox)
        self.lineEdit_output_path.setObjectName(u"lineEdit_output_path")

        self.gridLayout.addWidget(self.lineEdit_output_path, 5, 1, 1, 4)

        self.label_7 = QLabel(self.groupBox)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout.addWidget(self.label_7, 5, 0, 1, 1)

        self.lineEdit_border_title = QLineEdit(self.groupBox)
        self.lineEdit_border_title.setObjectName(u"lineEdit_border_title")

        self.gridLayout.addWidget(self.lineEdit_border_title, 3, 1, 1, 5)

        self.lineEdit_output_file_name = QLineEdit(self.groupBox)
        self.lineEdit_output_file_name.setObjectName(u"lineEdit_output_file_name")

        self.gridLayout.addWidget(self.lineEdit_output_file_name, 6, 1, 1, 4)

        self.label_angle = QLabel(self.groupBox)
        self.label_angle.setObjectName(u"label_angle")

        self.gridLayout.addWidget(self.label_angle, 8, 4, 1, 2)

        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 3, 0, 1, 1)

        self.label_9 = QLabel(self.groupBox)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout.addWidget(self.label_9, 4, 0, 1, 1)

        self.label_8 = QLabel(self.groupBox)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout.addWidget(self.label_8, 6, 0, 1, 1)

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

        self.gridLayout.addWidget(self.pushButton_create_border, 7, 2, 1, 4)

        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 8, 0, 1, 2)

        self.pushButton_browser_to_xlsx = QPushButton(self.groupBox)
        self.pushButton_browser_to_xlsx.setObjectName(u"pushButton_browser_to_xlsx")
        self.pushButton_browser_to_xlsx.setFont(font1)
        self.pushButton_browser_to_xlsx.setStyleSheet(u"QPushButton {\n"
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

        self.gridLayout.addWidget(self.pushButton_browser_to_xlsx, 0, 5, 1, 1)

        self.lineEdit_xlsx_path = QLineEdit(self.groupBox)
        self.lineEdit_xlsx_path.setObjectName(u"lineEdit_xlsx_path")

        self.gridLayout.addWidget(self.lineEdit_xlsx_path, 0, 1, 1, 4)

        self.comboBox_boder_type = QComboBox(self.groupBox)
        self.comboBox_boder_type.setObjectName(u"comboBox_boder_type")

        self.gridLayout.addWidget(self.comboBox_boder_type, 4, 1, 1, 5)


        self.verticalLayout.addWidget(self.groupBox)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"\u521b\u5efadxf\u683c\u5f0f\u56fe\u5ed3 by Mr.Wan", None))
        self.pushButton_info.setText(QCoreApplication.translate("Form", u"\u4f7f\u7528\u8bf4\u660e", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u521b\u5efadxf\u56fe\u5ed3\u53ca\u56fe\u793a", None))
        self.pushButton_browser_to_output_path.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.lineEdit_output_path.setPlaceholderText(QCoreApplication.translate("Form", u"\u53ef\u9009,\u9ed8\u8ba4\u4e3a\u5f53\u524d\u8def\u5f84", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"\u8f93\u51fa\u8def\u5f84:", None))
        self.lineEdit_border_title.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
        self.lineEdit_output_file_name.setPlaceholderText(QCoreApplication.translate("Form", u"\u53ef\u9009,\u9ed8\u8ba4\u4e3a: \u56fe\u5ed3_<\u7c7b\u578b>.dxf", None))
        self.label_angle.setText(QCoreApplication.translate("Form", u"<\u521b\u5efa\u56fe\u5ed3\u540e\u663e\u793a>", None))
        self.label.setText(QCoreApplication.translate("Form", u"\u7eb5\u65ad\u9762\u6210\u679c\u8868\uff1a", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"\u56fe\u5ed3\u6807\u9898:", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"\u56fe\u5ed3\u7c7b\u578b:", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"\u6587\u4ef6\u540d:", None))
        self.pushButton_create_border.setText(QCoreApplication.translate("Form", u"\u521b\u5efa\u56fe\u5ed3", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u751f\u6210\u56fe\u5ed3\u7684\u65cb\u8f6c\u89d2\u5ea6(\u9006\u65f6\u9488\u4e3a\u6b63)\u4e3a:", None))
        self.pushButton_browser_to_xlsx.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.lineEdit_xlsx_path.setPlaceholderText(QCoreApplication.translate("Form", u"\u5fc5\u586b", None))
        self.comboBox_boder_type.setPlaceholderText(QCoreApplication.translate("Form", u"\u56fe\u5ed3\u7c7b\u578b\uff08\u5f53\u524d\u7248\u672c\u652f\u6301\u8def\u7531\u56fe\u6c34\u6df1\u56fe\uff0c\u5f85\u5b8c\u5584\uff09", None))
    # retranslateUi

