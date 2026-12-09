# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'XYZ_to_DAT_ui.ui'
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
        Form.resize(646, 527)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(16)
        self.label.setFont(font)

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.pushButton_conv2dat = QPushButton(Form)
        self.pushButton_conv2dat.setObjectName(u"pushButton_conv2dat")
        self.pushButton_conv2dat.setFont(font)

        self.gridLayout.addWidget(self.pushButton_conv2dat, 5, 1, 1, 1)

        self.label_7 = QLabel(Form)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setFont(font)

        self.gridLayout.addWidget(self.label_7, 1, 0, 1, 1)

        self.pushButton_7first = QPushButton(Form)
        self.pushButton_7first.setObjectName(u"pushButton_7first")
        self.pushButton_7first.setFont(font)

        self.gridLayout.addWidget(self.pushButton_7first, 6, 1, 1, 1)

        self.pushButton_browser_to_xyz = QPushButton(Form)
        self.pushButton_browser_to_xyz.setObjectName(u"pushButton_browser_to_xyz")
        self.pushButton_browser_to_xyz.setFont(font)

        self.gridLayout.addWidget(self.pushButton_browser_to_xyz, 0, 2, 1, 1)

        self.pushButton_browser_to_output_folder = QPushButton(Form)
        self.pushButton_browser_to_output_folder.setObjectName(u"pushButton_browser_to_output_folder")
        self.pushButton_browser_to_output_folder.setFont(font)

        self.gridLayout.addWidget(self.pushButton_browser_to_output_folder, 1, 2, 1, 1)

        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setFont(font)
        self.gridLayout_2 = QGridLayout(self.groupBox)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label_6 = QLabel(self.groupBox)
        self.label_6.setObjectName(u"label_6")
        font1 = QFont()
        font1.setPointSize(9)
        self.label_6.setFont(font1)

        self.gridLayout_2.addWidget(self.label_6, 5, 0, 1, 2)

        self.lineEdit_offset_z = QLineEdit(self.groupBox)
        self.lineEdit_offset_z.setObjectName(u"lineEdit_offset_z")

        self.gridLayout_2.addWidget(self.lineEdit_offset_z, 3, 1, 1, 1)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setFont(font)

        self.gridLayout_2.addWidget(self.label_2, 0, 0, 1, 1)

        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout_2.addWidget(self.label_5, 4, 0, 1, 1)

        self.lineEdit_offset_6 = QLineEdit(self.groupBox)
        self.lineEdit_offset_6.setObjectName(u"lineEdit_offset_6")

        self.gridLayout_2.addWidget(self.lineEdit_offset_6, 2, 1, 1, 1)

        self.comboBox_enable_invert = QComboBox(self.groupBox)
        self.comboBox_enable_invert.setObjectName(u"comboBox_enable_invert")
        self.comboBox_enable_invert.setEditable(False)

        self.gridLayout_2.addWidget(self.comboBox_enable_invert, 4, 1, 1, 1)

        self.lineEdit_offset_7 = QLineEdit(self.groupBox)
        self.lineEdit_offset_7.setObjectName(u"lineEdit_offset_7")

        self.gridLayout_2.addWidget(self.lineEdit_offset_7, 0, 1, 1, 1)

        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font)

        self.gridLayout_2.addWidget(self.label_4, 3, 0, 1, 1)

        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font)

        self.gridLayout_2.addWidget(self.label_3, 2, 0, 1, 1)

        self.label_8 = QLabel(self.groupBox)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout_2.addWidget(self.label_8, 6, 0, 1, 1)

        self.comboBox_add_index = QComboBox(self.groupBox)
        self.comboBox_add_index.setObjectName(u"comboBox_add_index")
        self.comboBox_add_index.setEditable(False)

        self.gridLayout_2.addWidget(self.comboBox_add_index, 6, 1, 1, 1)


        self.gridLayout.addWidget(self.groupBox, 2, 0, 1, 3)

        self.lineEdit_xyz_path = QLineEdit(Form)
        self.lineEdit_xyz_path.setObjectName(u"lineEdit_xyz_path")
        self.lineEdit_xyz_path.setFont(font)

        self.gridLayout.addWidget(self.lineEdit_xyz_path, 0, 1, 1, 1)

        self.lineEdit_output_folder = QLineEdit(Form)
        self.lineEdit_output_folder.setObjectName(u"lineEdit_output_folder")
        self.lineEdit_output_folder.setFont(font)

        self.gridLayout.addWidget(self.lineEdit_output_folder, 1, 1, 1, 1)

        self.pushButton_6first = QPushButton(Form)
        self.pushButton_6first.setObjectName(u"pushButton_6first")
        self.pushButton_6first.setFont(font)

        self.gridLayout.addWidget(self.pushButton_6first, 7, 1, 1, 1)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"XYZ\u4e0eDAT\u8f6c\u6362\u5668 by Mr.Wan", None))
        self.label.setText(QCoreApplication.translate("Form", u"XYZ\u6587\u4ef6\u5730\u5740\uff1a", None))
        self.pushButton_conv2dat.setText(QCoreApplication.translate("Form", u"\u751f\u6210CASS DAT\u683c\u5f0f", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"\u8f93\u51fa\u6587\u4ef6\u5939\uff1a", None))
        self.pushButton_7first.setText(QCoreApplication.translate("Form", u"\u4ea4\u6362XY\u987a\u5e8f\uff0c\u51487\u540e6", None))
        self.pushButton_browser_to_xyz.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.pushButton_browser_to_output_folder.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u6570\u636e\u4fee\u6b63", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"NOTE: Z\u503c\u8fd0\u7b97\u9075\u5faa\u5148\u52a0\u540e\u53d6\u53cd\u539f\u5219\u3002\u3002", None))
        self.lineEdit_offset_z.setText(QCoreApplication.translate("Form", u"0", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u5317\u5411\u504f\u79fb\uff08\u5411\u5317\u4e3a\u6b63\uff09\uff1a", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Z\u503c\u6574\u4f53\u53d6\u53cd\uff1a", None))
        self.lineEdit_offset_6.setText(QCoreApplication.translate("Form", u"0", None))
        self.comboBox_enable_invert.setCurrentText("")
        self.lineEdit_offset_7.setText(QCoreApplication.translate("Form", u"0", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Z\u503c\u6574\u4f53\u52a0\u4e0a\uff1a", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u4e1c\u65b9\u5411\u504f\u79fb\u91cf\uff08\u5411\u4e1c\u4e3a\u6b63\uff09\uff1a", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"DAT\u6587\u4ef6\u4e2d\u662f\u5426\u9700\u8981\u6807\u53f7\uff1a", None))
        self.comboBox_add_index.setCurrentText("")
        self.pushButton_6first.setText(QCoreApplication.translate("Form", u"\u4ea4\u6362XY\u987a\u5e8f\uff0c\u51486\u540e7", None))
    # retranslateUi

