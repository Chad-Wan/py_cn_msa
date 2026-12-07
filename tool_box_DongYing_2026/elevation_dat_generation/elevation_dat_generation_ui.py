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
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(521, 334)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        font = QFont()
        font.setPointSize(13)
        self.groupBox.setFont(font)
        self.gridLayout = QGridLayout(self.groupBox)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lineEdit_dat_path = QLineEdit(self.groupBox)
        self.lineEdit_dat_path.setObjectName(u"lineEdit_dat_path")

        self.gridLayout.addWidget(self.lineEdit_dat_path, 3, 0, 1, 1)

        self.lineEdit_output_path = QLineEdit(self.groupBox)
        self.lineEdit_output_path.setObjectName(u"lineEdit_output_path")

        self.gridLayout.addWidget(self.lineEdit_output_path, 5, 0, 1, 1)

        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 4, 0, 1, 1)

        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 2, 0, 1, 1)

        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)

        self.pushButton_browser2dat = QPushButton(self.groupBox)
        self.pushButton_browser2dat.setObjectName(u"pushButton_browser2dat")

        self.gridLayout.addWidget(self.pushButton_browser2dat, 3, 1, 1, 1)

        self.pushButton_browser2outputfolder = QPushButton(self.groupBox)
        self.pushButton_browser2outputfolder.setObjectName(u"pushButton_browser2outputfolder")

        self.gridLayout.addWidget(self.pushButton_browser2outputfolder, 5, 1, 1, 1)

        self.lineEdit_xlsx_path = QLineEdit(self.groupBox)
        self.lineEdit_xlsx_path.setObjectName(u"lineEdit_xlsx_path")

        self.gridLayout.addWidget(self.lineEdit_xlsx_path, 1, 0, 1, 1)

        self.pushButton_browser2xlsx = QPushButton(self.groupBox)
        self.pushButton_browser2xlsx.setObjectName(u"pushButton_browser2xlsx")

        self.gridLayout.addWidget(self.pushButton_browser2xlsx, 1, 1, 1, 1)

        self.pushButton_start_generation = QPushButton(self.groupBox)
        self.pushButton_start_generation.setObjectName(u"pushButton_start_generation")

        self.gridLayout.addWidget(self.pushButton_start_generation, 6, 0, 1, 2)


        self.verticalLayout.addWidget(self.groupBox)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"\u6d77\u5e95\u6807\u9ad8\u7ba1\u9876\u6807\u9ad8dat\u751f\u6210\u5668 by Mr.Wan", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u751f\u6210\u6d77\u5e95\u6807\u9ad8.dat\u548c\u7ba1\u9876\u6807\u9ad8.dat", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u8f93\u51fa\u6587\u4ef6\u5939\uff1a", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u6d77\u7ba1\u76f8\u5bf9\u6d77\u5e95\u4f4d\u7f6e\uff08dat\uff09\u6587\u4ef6\u8def\u5f84\uff1a", None))
        self.label.setText(QCoreApplication.translate("Form", u"\u7eb5\u65ad\u9762\u6210\u679c\u8868\uff08xlsx\uff09\u6587\u4ef6\u8def\u5f84\uff1a", None))
        self.pushButton_browser2dat.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.pushButton_browser2outputfolder.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.pushButton_browser2xlsx.setText(QCoreApplication.translate("Form", u"\u6d4f\u89c8", None))
        self.pushButton_start_generation.setText(QCoreApplication.translate("Form", u"\u751f\u6210 \u6d77\u5e95\u6807\u9ad8.dat \u548c \u7ba1\u9876\u6807\u9ad8.dat", None))
    # retranslateUi

