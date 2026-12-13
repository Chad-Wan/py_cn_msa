# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tool_box_DongYing_2026_ui.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QMainWindow,
    QMenu, QMenuBar, QPushButton, QSizePolicy,
    QSpacerItem, QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(511, 283)
        self.action_info = QAction(MainWindow)
        self.action_info.setObjectName(u"action_info")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        font = QFont()
        font.setPointSize(12)
        self.groupBox.setFont(font)
        self.groupBox.setAlignment(Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.verticalLayout = QVBoxLayout(self.groupBox)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.pushButton_create_cad_border = QPushButton(self.groupBox)
        self.pushButton_create_cad_border.setObjectName(u"pushButton_create_cad_border")
        self.pushButton_create_cad_border.setFont(font)
        self.pushButton_create_cad_border.setStyleSheet(u"QPushButton {\n"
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

        self.verticalLayout.addWidget(self.pushButton_create_cad_border)

        self.pushButton_create_profile_dxf = QPushButton(self.groupBox)
        self.pushButton_create_profile_dxf.setObjectName(u"pushButton_create_profile_dxf")
        self.pushButton_create_profile_dxf.setEnabled(True)
        self.pushButton_create_profile_dxf.setFont(font)
        self.pushButton_create_profile_dxf.setStyleSheet(u"QPushButton {\n"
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

        self.verticalLayout.addWidget(self.pushButton_create_profile_dxf)

        self.pushButton_dat2dxf = QPushButton(self.groupBox)
        self.pushButton_dat2dxf.setObjectName(u"pushButton_dat2dxf")
        self.pushButton_dat2dxf.setFont(font)
        self.pushButton_dat2dxf.setStyleSheet(u"QPushButton {\n"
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

        self.verticalLayout.addWidget(self.pushButton_dat2dxf)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.gridLayout.addWidget(self.groupBox, 0, 0, 1, 1)

        self.groupBox_2 = QGroupBox(self.centralwidget)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setFont(font)
        self.groupBox_2.setAlignment(Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.verticalLayout_2 = QVBoxLayout(self.groupBox_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.pushButton_xyz2dat = QPushButton(self.groupBox_2)
        self.pushButton_xyz2dat.setObjectName(u"pushButton_xyz2dat")
        self.pushButton_xyz2dat.setFont(font)
        self.pushButton_xyz2dat.setStyleSheet(u"QPushButton {\n"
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

        self.verticalLayout_2.addWidget(self.pushButton_xyz2dat)

        self.pushButton_dat_gen = QPushButton(self.groupBox_2)
        self.pushButton_dat_gen.setObjectName(u"pushButton_dat_gen")
        self.pushButton_dat_gen.setFont(font)
        self.pushButton_dat_gen.setStyleSheet(u"QPushButton {\n"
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

        self.verticalLayout_2.addWidget(self.pushButton_dat_gen)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_2)


        self.gridLayout.addWidget(self.groupBox_2, 0, 1, 1, 1)

        self.groupBox_3 = QGroupBox(self.centralwidget)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.groupBox_3.setFont(font)
        self.groupBox_3.setAlignment(Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.verticalLayout_3 = QVBoxLayout(self.groupBox_3)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.pushButton_xyz2dat_2 = QPushButton(self.groupBox_3)
        self.pushButton_xyz2dat_2.setObjectName(u"pushButton_xyz2dat_2")
        self.pushButton_xyz2dat_2.setEnabled(False)
        self.pushButton_xyz2dat_2.setFont(font)
        self.pushButton_xyz2dat_2.setStyleSheet(u"")

        self.verticalLayout_3.addWidget(self.pushButton_xyz2dat_2)

        self.pushButton_dat_gen_2 = QPushButton(self.groupBox_3)
        self.pushButton_dat_gen_2.setObjectName(u"pushButton_dat_gen_2")
        self.pushButton_dat_gen_2.setEnabled(False)
        self.pushButton_dat_gen_2.setFont(font)
        self.pushButton_dat_gen_2.setStyleSheet(u"")

        self.verticalLayout_3.addWidget(self.pushButton_dat_gen_2)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer_3)


        self.gridLayout.addWidget(self.groupBox_3, 0, 2, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menu = QMenu(self.menubar)
        self.menu.setObjectName(u"menu")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menu.menuAction())
        self.menu.addAction(self.action_info)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u7ba1\u7f06\u5de5\u5177\u7bb1 V1.5 by Mr.Wan", None))
        self.action_info.setText(QCoreApplication.translate("MainWindow", u"\u7ba1\u7f06\u5de5\u5177\u7bb1\u8bf4\u660e\u4e66", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"cad \u76f8\u5173", None))
        self.pushButton_create_cad_border.setText(QCoreApplication.translate("MainWindow", u"\u751f\u6210\u6c34\u6df1/\u8def\u7531\u56fe\n"
"dxf\u6bcd\u7248", None))
        self.pushButton_create_profile_dxf.setText(QCoreApplication.translate("MainWindow", u"\u751f\u6210\u65ad\u9762\u56fe\n"
"dxf\u6bcd\u7248", None))
        self.pushButton_dat2dxf.setText(QCoreApplication.translate("MainWindow", u"dat\u8f6cdxf", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"\u6570\u636e\u5904\u7406", None))
        self.pushButton_xyz2dat.setText(QCoreApplication.translate("MainWindow", u"XYZ\u8f6cdat", None))
        self.pushButton_dat_gen.setText(QCoreApplication.translate("MainWindow", u"\u751f\u6210\n"
"\u7ba1\u9876\u6807\u9ad8dat\n"
"\u6d77\u5e95\u6807\u9ad8dat", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"\u62a5\u544a\u8868\u683c\u751f\u6210", None))
        self.pushButton_xyz2dat_2.setText(QCoreApplication.translate("MainWindow", u"\u7ba1\u7f06\u8def\u7531\u60c5\u51b5\u62a5\u544a", None))
        self.pushButton_dat_gen_2.setText(QCoreApplication.translate("MainWindow", u"\u7ba1\u7f06\u8def\u7531\u60c5\u51b5\u7edf\u8ba1", None))
        self.menu.setTitle(QCoreApplication.translate("MainWindow", u"\u5e2e\u52a9/\u8bf4\u660e", None))
    # retranslateUi

