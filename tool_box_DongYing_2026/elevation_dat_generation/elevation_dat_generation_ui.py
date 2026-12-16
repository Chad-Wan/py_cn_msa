# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'elevation_dat_generation_ui.ui'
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
        Form.resize(666, 389)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        font = QFont()
        font.setPointSize(13)
        self.groupBox.setFont(font)
        self.gridLayout = QGridLayout(self.groupBox)
        self.gridLayout.setObjectName(u"gridLayout")
        self.pushButton_browser2dat = QPushButton(self.groupBox)
        self.pushButton_browser2dat.setObjectName(u"pushButton_browser2dat")

        self.gridLayout.addWidget(self.pushButton_browser2dat, 6, 3, 1, 1)

        self.lineEdit_dat_path = QLineEdit(self.groupBox)
        self.lineEdit_dat_path.setObjectName(u"lineEdit_dat_path")

        self.gridLayout.addWidget(self.lineEdit_dat_path, 6, 0, 1, 3)

        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 3, 0, 1, 3)

        self.lineEdit_xlsx_path = QLineEdit(self.groupBox)
        self.lineEdit_xlsx_path.setObjectName(u"lineEdit_xlsx_path")

        self.gridLayout.addWidget(self.lineEdit_xlsx_path, 4, 0, 1, 3)

        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout.addWidget(self.label_5, 1, 0, 1, 1)

        self.pushButton_browser2xlsx = QPushButton(self.groupBox)
        self.pushButton_browser2xlsx.setObjectName(u"pushButton_browser2xlsx")

        self.gridLayout.addWidget(self.pushButton_browser2xlsx, 4, 3, 1, 1)

        self.pushButton_browser2outputfolder = QPushButton(self.groupBox)
        self.pushButton_browser2outputfolder.setObjectName(u"pushButton_browser2outputfolder")

        self.gridLayout.addWidget(self.pushButton_browser2outputfolder, 8, 3, 1, 1)

        self.pushButton_start_generation = QPushButton(self.groupBox)
        self.pushButton_start_generation.setObjectName(u"pushButton_start_generation")

        self.gridLayout.addWidget(self.pushButton_start_generation, 9, 1, 1, 2)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 5, 0, 1, 3)

        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 7, 0, 1, 2)

        self.lineEdit_output_path = QLineEdit(self.groupBox)
        self.lineEdit_output_path.setObjectName(u"lineEdit_output_path")

        self.gridLayout.addWidget(self.lineEdit_output_path, 8, 0, 1, 3)

        self.comboBox_xlsx_direction = QComboBox(self.groupBox)
        self.comboBox_xlsx_direction.setObjectName(u"comboBox_xlsx_direction")

        self.gridLayout.addWidget(self.comboBox_xlsx_direction, 1, 1, 1, 1)

        self.label_6 = QLabel(self.groupBox)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout.addWidget(self.label_6, 2, 0, 1, 1)

        self.comboBox_dat_direction = QComboBox(self.groupBox)
        self.comboBox_dat_direction.setObjectName(u"comboBox_dat_direction")

        self.gridLayout.addWidget(self.comboBox_dat_direction, 2, 1, 1, 1)

        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")
        font1 = QFont()
        font1.setPointSize(13)
        font1.setBold(True)
        self.label_4.setFont(font1)

        self.gridLayout.addWidget(self.label_4, 0, 0, 1, 4)

        self.gridLayout.setColumnStretch(0, 1)
        self.gridLayout.setColumnStretch(1, 1)
        self.gridLayout.setColumnStretch(2, 1)
        self.gridLayout.setColumnStretch(3, 1)
        self.gridLayout.setColumnMinimumWidth(0, 1)
        self.gridLayout.setColumnMinimumWidth(1, 1)
        self.gridLayout.setColumnMinimumWidth(2, 1)
        self.gridLayout.setColumnMinimumWidth(3, 1)

        self.verticalLayout.addWidget(self.groupBox)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"\u6d77\u5e95\u6807\u9ad8\u7ba1\u9876\u6807\u9ad8dat\u751f\u6210\u5668 by Mr.Wan", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u751f\u6210\u6d77\u5e95\u6807\u9ad8.dat\u548c\u7ba1\u9876\u6807\u9ad8.dat", None))
        self.pushButton_browser2dat.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.label.setText(QCoreApplication.translate("Form", u"\u7eb5\u65ad\u9762\u6210\u679c\u8868\uff08xlsx\uff09\u6587\u4ef6\u8def\u5f84\uff1a", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"\u6210\u679c\u8868\u6b63\u65b9\u5411\uff1a", None))
        self.pushButton_browser2xlsx.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.pushButton_browser2outputfolder.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.pushButton_start_generation.setText(QCoreApplication.translate("Form", u"\u751f\u6210 \u6d77\u5e95\u6807\u9ad8.dat \u548c \u7ba1\u9876\u6807\u9ad8.dat", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u6d77\u7ba1\u76f8\u5bf9\u6d77\u5e95\u4f4d\u7f6e\uff08dat\uff09\u6587\u4ef6\u8def\u5f84\uff1a", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u8f93\u51fa\u6587\u4ef6\u5939\uff1a", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"dat\u6587\u4ef6\u6b63\u65b9\u5411\uff1a", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"\u6ce8\u610f: \u6240\u6709\u7684\u8f93\u5165\u6587\u4ef6\u90fd\u5e94\u8be5\u9075\u5faa\u5411\u6d77\u5e95\u65b9\u5411\u4e3a\u6b63\u65b9\u5411,\n"
"\u5426\u5219\u8bf7\u6839\u636e\u5b9e\u9645\u60c5\u51b5\u66f4\u6539\u4e0b\u9762\u4e24\u9879", None))
    # retranslateUi

