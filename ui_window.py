# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'window.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QStackedWidget,
    QStatusBar, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)
import resource_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(804, 720)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.widget_2 = QWidget(self.centralwidget)
        self.widget_2.setObjectName(u"widget_2")
        self.widget_2.setStyleSheet(u"\n"
"color: rgb(255, 255, 255);\n"
"background-color: rgb(85, 85, 127);")
        self.verticalLayout_4 = QVBoxLayout(self.widget_2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_2 = QLabel(self.widget_2)
        self.label_2.setObjectName(u"label_2")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_2.sizePolicy().hasHeightForWidth())
        self.label_2.setSizePolicy(sizePolicy)
        self.label_2.setMaximumSize(QSize(65, 65))
        self.label_2.setPixmap(QPixmap(u":/images/Custom-Icon-Design-Pretty-Office-11-Shop.512.png"))
        self.label_2.setScaledContents(True)

        self.horizontalLayout.addWidget(self.label_2)

        self.label_3 = QLabel(self.widget_2)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"font: 600 italic 14pt \"Segoe UI\";")

        self.horizontalLayout.addWidget(self.label_3)


        self.verticalLayout_4.addLayout(self.horizontalLayout)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.dashboard_btn_2 = QPushButton(self.widget_2)
        self.dashboard_btn_2.setObjectName(u"dashboard_btn_2")
        self.dashboard_btn_2.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}\n"
"")
        icon = QIcon()
        icon.addFile(u":/images/dashboard.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.dashboard_btn_2.setIcon(icon)
        self.dashboard_btn_2.setCheckable(True)
        self.dashboard_btn_2.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.dashboard_btn_2)

        self.store_btn_2 = QPushButton(self.widget_2)
        self.store_btn_2.setObjectName(u"store_btn_2")
        self.store_btn_2.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon1 = QIcon()
        icon1.addFile(u":/images/vecteezy_store-3d-illustration_13391052.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.store_btn_2.setIcon(icon1)
        self.store_btn_2.setCheckable(True)
        self.store_btn_2.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.store_btn_2)

        self.supplier_btn_2 = QPushButton(self.widget_2)
        self.supplier_btn_2.setObjectName(u"supplier_btn_2")
        self.supplier_btn_2.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon2 = QIcon()
        icon2.addFile(u":/images/icons8-supplier-94.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.supplier_btn_2.setIcon(icon2)
        self.supplier_btn_2.setCheckable(True)
        self.supplier_btn_2.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.supplier_btn_2)

        self.report_btn_2 = QPushButton(self.widget_2)
        self.report_btn_2.setObjectName(u"report_btn_2")
        self.report_btn_2.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon3 = QIcon()
        icon3.addFile(u":/images/take-note.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.report_btn_2.setIcon(icon3)
        self.report_btn_2.setCheckable(True)
        self.report_btn_2.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.report_btn_2)

        self.budget_btn_2 = QPushButton(self.widget_2)
        self.budget_btn_2.setObjectName(u"budget_btn_2")
        self.budget_btn_2.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon4 = QIcon()
        icon4.addFile(u":/images/financessmall2.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.budget_btn_2.setIcon(icon4)
        self.budget_btn_2.setCheckable(True)
        self.budget_btn_2.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.budget_btn_2)

        self.transaction_btn_2 = QPushButton(self.widget_2)
        self.transaction_btn_2.setObjectName(u"transaction_btn_2")
        self.transaction_btn_2.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon5 = QIcon()
        icon5.addFile(u":/images/Webiconset-E-Commerce-Secure-payment.128.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.transaction_btn_2.setIcon(icon5)
        self.transaction_btn_2.setCheckable(True)
        self.transaction_btn_2.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.transaction_btn_2)

        self.expenses_btn_2 = QPushButton(self.widget_2)
        self.expenses_btn_2.setObjectName(u"expenses_btn_2")
        self.expenses_btn_2.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon6 = QIcon()
        icon6.addFile(u":/images/budget_11254512.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.expenses_btn_2.setIcon(icon6)
        self.expenses_btn_2.setCheckable(True)
        self.expenses_btn_2.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.expenses_btn_2)

        self.customer_btn_2 = QPushButton(self.widget_2)
        self.customer_btn_2.setObjectName(u"customer_btn_2")
        self.customer_btn_2.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon7 = QIcon()
        icon7.addFile(u":/images/user.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.customer_btn_2.setIcon(icon7)
        self.customer_btn_2.setCheckable(True)
        self.customer_btn_2.setAutoExclusive(True)

        self.verticalLayout_3.addWidget(self.customer_btn_2)


        self.verticalLayout_4.addLayout(self.verticalLayout_3)

        self.verticalSpacer_2 = QSpacerItem(20, 211, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_2)

        self.pushButton_17 = QPushButton(self.widget_2)
        self.pushButton_17.setObjectName(u"pushButton_17")
        self.pushButton_17.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon8 = QIcon()
        icon8.addFile(u":/images/user-logout.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_17.setIcon(icon8)
        self.pushButton_17.setCheckable(True)
        self.pushButton_17.setAutoExclusive(True)

        self.verticalLayout_4.addWidget(self.pushButton_17)


        self.gridLayout.addWidget(self.widget_2, 0, 1, 2, 1)

        self.widget_3 = QWidget(self.centralwidget)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setStyleSheet(u"background-color: rgb(85, 85, 127);")
        self.horizontalLayout_3 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.pushButton = QPushButton(self.widget_3)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon9 = QIcon()
        icon9.addFile(u":/images/menu-bar.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon9)
        self.pushButton.setIconSize(QSize(35, 35))
        self.pushButton.setCheckable(True)

        self.horizontalLayout_3.addWidget(self.pushButton)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_5 = QLabel(self.widget_3)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setStyleSheet(u"font: 600 italic 14pt \"Segoe UI\";\n"
"font: 600 italic 12pt \"Segoe UI\";")

        self.verticalLayout_5.addWidget(self.label_5)

        self.label_6 = QLabel(self.widget_3)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setStyleSheet(u"font: 350 italic 9pt \"Segoe UI\";")

        self.verticalLayout_5.addWidget(self.label_6)


        self.horizontalLayout_3.addLayout(self.verticalLayout_5)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.pushButton_2 = QPushButton(self.widget_3)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon10 = QIcon()
        icon10.addFile(u":/images/search (1).png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_2.setIcon(icon10)
        self.pushButton_2.setIconSize(QSize(20, 20))
        self.pushButton_2.setCheckable(True)

        self.horizontalLayout_2.addWidget(self.pushButton_2)

        self.lineEdit = QLineEdit(self.widget_3)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setStyleSheet(u"QLineEdit{;\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_2.addWidget(self.lineEdit)

        self.label_4 = QLabel(self.widget_3)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMaximumSize(QSize(35, 35))
        self.label_4.setPixmap(QPixmap(u":/images/profile.png"))
        self.label_4.setScaledContents(True)

        self.horizontalLayout_2.addWidget(self.label_4)


        self.horizontalLayout_3.addLayout(self.horizontalLayout_2)


        self.gridLayout.addWidget(self.widget_3, 0, 2, 1, 1)

        self.widget_4 = QWidget(self.centralwidget)
        self.widget_4.setObjectName(u"widget_4")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.widget_4.sizePolicy().hasHeightForWidth())
        self.widget_4.setSizePolicy(sizePolicy1)
        self.widget_4.setStyleSheet(u"background-color: rgb(85, 85, 127);")
        self.verticalLayout_13 = QVBoxLayout(self.widget_4)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.stackedWidget = QStackedWidget(self.widget_4)
        self.stackedWidget.setObjectName(u"stackedWidget")
        sizePolicy1.setHeightForWidth(self.stackedWidget.sizePolicy().hasHeightForWidth())
        self.stackedWidget.setSizePolicy(sizePolicy1)
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.verticalLayout_46 = QVBoxLayout(self.page)
        self.verticalLayout_46.setObjectName(u"verticalLayout_46")
        self.verticalLayout_45 = QVBoxLayout()
        self.verticalLayout_45.setObjectName(u"verticalLayout_45")
        self.verticalLayout_43 = QVBoxLayout()
        self.verticalLayout_43.setObjectName(u"verticalLayout_43")
        self.horizontalLayout_78 = QHBoxLayout()
        self.horizontalLayout_78.setObjectName(u"horizontalLayout_78")
        self.label_89 = QLabel(self.page)
        self.label_89.setObjectName(u"label_89")
        self.label_89.setMaximumSize(QSize(65, 65))
        self.label_89.setPixmap(QPixmap(u":/images/dashboard.png"))
        self.label_89.setScaledContents(True)

        self.horizontalLayout_78.addWidget(self.label_89)

        self.label_90 = QLabel(self.page)
        self.label_90.setObjectName(u"label_90")
        self.label_90.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_78.addWidget(self.label_90)


        self.verticalLayout_43.addLayout(self.horizontalLayout_78)

        self.label_91 = QLabel(self.page)
        self.label_91.setObjectName(u"label_91")
        self.label_91.setMaximumSize(QSize(16777215, 16777215))
        self.label_91.setStyleSheet(u"font: 350 italic 12pt \"Segoe UI\";")

        self.verticalLayout_43.addWidget(self.label_91)


        self.verticalLayout_45.addLayout(self.verticalLayout_43)

        self.verticalLayout_44 = QVBoxLayout()
        self.verticalLayout_44.setObjectName(u"verticalLayout_44")
        self.horizontalLayout_80 = QHBoxLayout()
        self.horizontalLayout_80.setObjectName(u"horizontalLayout_80")
        self.show_supplier_btn = QPushButton(self.page)
        self.show_supplier_btn.setObjectName(u"show_supplier_btn")
        self.show_supplier_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon11 = QIcon()
        icon11.addFile(u":/images/vecteezy_an-open-eye-icon-isolated_55810413.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.show_supplier_btn.setIcon(icon11)
        self.show_supplier_btn.setIconSize(QSize(30, 30))
        self.show_supplier_btn.setCheckable(True)
        self.show_supplier_btn.setAutoExclusive(True)

        self.horizontalLayout_80.addWidget(self.show_supplier_btn)

        self.show_report_btn = QPushButton(self.page)
        self.show_report_btn.setObjectName(u"show_report_btn")
        self.show_report_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.show_report_btn.setIcon(icon11)
        self.show_report_btn.setIconSize(QSize(30, 30))
        self.show_report_btn.setCheckable(True)
        self.show_report_btn.setAutoExclusive(True)

        self.horizontalLayout_80.addWidget(self.show_report_btn)

        self.show_budget_btn = QPushButton(self.page)
        self.show_budget_btn.setObjectName(u"show_budget_btn")
        self.show_budget_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.show_budget_btn.setIcon(icon11)
        self.show_budget_btn.setIconSize(QSize(30, 30))
        self.show_budget_btn.setCheckable(True)
        self.show_budget_btn.setAutoExclusive(True)

        self.horizontalLayout_80.addWidget(self.show_budget_btn)


        self.verticalLayout_44.addLayout(self.horizontalLayout_80)

        self.horizontalLayout_79 = QHBoxLayout()
        self.horizontalLayout_79.setObjectName(u"horizontalLayout_79")
        self.show_transactions_btn = QPushButton(self.page)
        self.show_transactions_btn.setObjectName(u"show_transactions_btn")
        self.show_transactions_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon12 = QIcon()
        icon12.addFile(u":/images/vecteezy_eye-3d-rendering-icon-illustration_28203822.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.show_transactions_btn.setIcon(icon12)
        self.show_transactions_btn.setIconSize(QSize(30, 30))
        self.show_transactions_btn.setCheckable(True)
        self.show_transactions_btn.setAutoExclusive(True)

        self.horizontalLayout_79.addWidget(self.show_transactions_btn)

        self.show_expenses_btn = QPushButton(self.page)
        self.show_expenses_btn.setObjectName(u"show_expenses_btn")
        self.show_expenses_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.show_expenses_btn.setIcon(icon12)
        self.show_expenses_btn.setIconSize(QSize(30, 30))
        self.show_expenses_btn.setCheckable(True)
        self.show_expenses_btn.setAutoExclusive(True)

        self.horizontalLayout_79.addWidget(self.show_expenses_btn)

        self.show_demands_bnt = QPushButton(self.page)
        self.show_demands_bnt.setObjectName(u"show_demands_bnt")
        self.show_demands_bnt.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.show_demands_bnt.setIcon(icon12)
        self.show_demands_bnt.setIconSize(QSize(30, 30))
        self.show_demands_bnt.setCheckable(True)
        self.show_demands_bnt.setAutoExclusive(True)

        self.horizontalLayout_79.addWidget(self.show_demands_bnt)


        self.verticalLayout_44.addLayout(self.horizontalLayout_79)

        self.show_store_btn = QPushButton(self.page)
        self.show_store_btn.setObjectName(u"show_store_btn")
        self.show_store_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.show_store_btn.setIcon(icon11)
        self.show_store_btn.setIconSize(QSize(30, 30))
        self.show_store_btn.setCheckable(True)
        self.show_store_btn.setAutoExclusive(True)

        self.verticalLayout_44.addWidget(self.show_store_btn)


        self.verticalLayout_45.addLayout(self.verticalLayout_44)

        self.dashboard_table = QTableWidget(self.page)
        self.dashboard_table.setObjectName(u"dashboard_table")
        self.dashboard_table.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(85, 85, 127);")

        self.verticalLayout_45.addWidget(self.dashboard_table)


        self.verticalLayout_46.addLayout(self.verticalLayout_45)

        self.stackedWidget.addWidget(self.page)
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.verticalLayout_16 = QVBoxLayout(self.page_3)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_15 = QVBoxLayout()
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_11 = QVBoxLayout()
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.horizontalLayout_24 = QHBoxLayout()
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.label_23 = QLabel(self.page_3)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setMaximumSize(QSize(65, 65))
        self.label_23.setPixmap(QPixmap(u":/images/icons8-factory-64.png"))
        self.label_23.setScaledContents(True)

        self.horizontalLayout_24.addWidget(self.label_23)

        self.label_24 = QLabel(self.page_3)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_24.addWidget(self.label_24)


        self.verticalLayout_11.addLayout(self.horizontalLayout_24)

        self.label_25 = QLabel(self.page_3)
        self.label_25.setObjectName(u"label_25")
        self.label_25.setStyleSheet(u"font: 600 italic 12pt \"Segoe UI\";")

        self.verticalLayout_11.addWidget(self.label_25)


        self.verticalLayout_15.addLayout(self.verticalLayout_11)

        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.label_26 = QLabel(self.page_3)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setStyleSheet(u"font: 600 italic 18pt \"Segoe UI\";")

        self.verticalLayout_12.addWidget(self.label_26)

        self.horizontalLayout_25 = QHBoxLayout()
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.label_27 = QLabel(self.page_3)
        self.label_27.setObjectName(u"label_27")

        self.horizontalLayout_25.addWidget(self.label_27)

        self.supplier_line_1 = QLineEdit(self.page_3)
        self.supplier_line_1.setObjectName(u"supplier_line_1")
        self.supplier_line_1.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_25.addWidget(self.supplier_line_1)


        self.verticalLayout_12.addLayout(self.horizontalLayout_25)

        self.horizontalLayout_26 = QHBoxLayout()
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.label_28 = QLabel(self.page_3)
        self.label_28.setObjectName(u"label_28")

        self.horizontalLayout_26.addWidget(self.label_28)

        self.supplier_line_2 = QLineEdit(self.page_3)
        self.supplier_line_2.setObjectName(u"supplier_line_2")
        self.supplier_line_2.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_26.addWidget(self.supplier_line_2)


        self.verticalLayout_12.addLayout(self.horizontalLayout_26)

        self.horizontalLayout_27 = QHBoxLayout()
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.label_29 = QLabel(self.page_3)
        self.label_29.setObjectName(u"label_29")

        self.horizontalLayout_27.addWidget(self.label_29)

        self.supplier_line_3 = QLineEdit(self.page_3)
        self.supplier_line_3.setObjectName(u"supplier_line_3")
        self.supplier_line_3.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_27.addWidget(self.supplier_line_3)


        self.verticalLayout_12.addLayout(self.horizontalLayout_27)

        self.horizontalLayout_28 = QHBoxLayout()
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.label_30 = QLabel(self.page_3)
        self.label_30.setObjectName(u"label_30")

        self.horizontalLayout_28.addWidget(self.label_30)

        self.supplier_line_4 = QLineEdit(self.page_3)
        self.supplier_line_4.setObjectName(u"supplier_line_4")
        self.supplier_line_4.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_28.addWidget(self.supplier_line_4)


        self.verticalLayout_12.addLayout(self.horizontalLayout_28)

        self.horizontalLayout_29 = QHBoxLayout()
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.label_31 = QLabel(self.page_3)
        self.label_31.setObjectName(u"label_31")

        self.horizontalLayout_29.addWidget(self.label_31)

        self.supplier_line_5 = QLineEdit(self.page_3)
        self.supplier_line_5.setObjectName(u"supplier_line_5")
        self.supplier_line_5.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_29.addWidget(self.supplier_line_5)


        self.verticalLayout_12.addLayout(self.horizontalLayout_29)

        self.horizontalLayout_30 = QHBoxLayout()
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.label_32 = QLabel(self.page_3)
        self.label_32.setObjectName(u"label_32")

        self.horizontalLayout_30.addWidget(self.label_32)

        self.supplier_line_6 = QLineEdit(self.page_3)
        self.supplier_line_6.setObjectName(u"supplier_line_6")
        self.supplier_line_6.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_30.addWidget(self.supplier_line_6)


        self.verticalLayout_12.addLayout(self.horizontalLayout_30)

        self.horizontalLayout_31 = QHBoxLayout()
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.label_33 = QLabel(self.page_3)
        self.label_33.setObjectName(u"label_33")

        self.horizontalLayout_31.addWidget(self.label_33)

        self.supplier_line_7 = QLineEdit(self.page_3)
        self.supplier_line_7.setObjectName(u"supplier_line_7")
        self.supplier_line_7.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_31.addWidget(self.supplier_line_7)


        self.verticalLayout_12.addLayout(self.horizontalLayout_31)


        self.verticalLayout_15.addLayout(self.verticalLayout_12)

        self.horizontalLayout_32 = QHBoxLayout()
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.add_supplier_btn = QPushButton(self.page_3)
        self.add_supplier_btn.setObjectName(u"add_supplier_btn")
        self.add_supplier_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon13 = QIcon()
        icon13.addFile(u":/images/plus (2).png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.add_supplier_btn.setIcon(icon13)
        self.add_supplier_btn.setCheckable(True)
        self.add_supplier_btn.setAutoExclusive(True)

        self.horizontalLayout_32.addWidget(self.add_supplier_btn)

        self.view_suppliers_btn = QPushButton(self.page_3)
        self.view_suppliers_btn.setObjectName(u"view_suppliers_btn")
        self.view_suppliers_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.view_suppliers_btn.setIcon(icon12)
        self.view_suppliers_btn.setIconSize(QSize(30, 30))
        self.view_suppliers_btn.setCheckable(True)
        self.view_suppliers_btn.setAutoExclusive(True)

        self.horizontalLayout_32.addWidget(self.view_suppliers_btn)

        self.remove_supplier_btn = QPushButton(self.page_3)
        self.remove_supplier_btn.setObjectName(u"remove_supplier_btn")
        self.remove_supplier_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: red;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon14 = QIcon()
        icon14.addFile(u":/images/delete.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.remove_supplier_btn.setIcon(icon14)
        self.remove_supplier_btn.setIconSize(QSize(16, 16))
        self.remove_supplier_btn.setCheckable(True)
        self.remove_supplier_btn.setAutoExclusive(True)

        self.horizontalLayout_32.addWidget(self.remove_supplier_btn)


        self.verticalLayout_15.addLayout(self.horizontalLayout_32)

        self.verticalLayout_14 = QVBoxLayout()
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.store_line_20 = QLineEdit(self.page_3)
        self.store_line_20.setObjectName(u"store_line_20")
        self.store_line_20.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_14.addWidget(self.store_line_20)

        self.supplier_table = QTableWidget(self.page_3)
        self.supplier_table.setObjectName(u"supplier_table")
        self.supplier_table.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(85, 85, 127);")

        self.verticalLayout_14.addWidget(self.supplier_table)


        self.verticalLayout_15.addLayout(self.verticalLayout_14)


        self.verticalLayout_16.addLayout(self.verticalLayout_15)

        self.stackedWidget.addWidget(self.page_3)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.verticalLayout_9 = QVBoxLayout(self.page_2)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_7 = QLabel(self.page_2)
        self.label_7.setObjectName(u"label_7")
        sizePolicy.setHeightForWidth(self.label_7.sizePolicy().hasHeightForWidth())
        self.label_7.setSizePolicy(sizePolicy)
        self.label_7.setMaximumSize(QSize(65, 65))
        self.label_7.setPixmap(QPixmap(u":/images/Dembsky-Social-Store-Forrst-shop.512.png"))
        self.label_7.setScaledContents(True)

        self.horizontalLayout_4.addWidget(self.label_7)

        self.label_8 = QLabel(self.page_2)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_4.addWidget(self.label_8)


        self.verticalLayout_6.addLayout(self.horizontalLayout_4)

        self.label_9 = QLabel(self.page_2)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setStyleSheet(u"font: 350 italic 12pt \"Segoe UI\";")

        self.verticalLayout_6.addWidget(self.label_9)


        self.verticalLayout_8.addLayout(self.verticalLayout_6)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_10 = QLabel(self.page_2)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setStyleSheet(u"font: 600 italic 18pt \"Segoe UI\";")

        self.verticalLayout_7.addWidget(self.label_10)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_11 = QLabel(self.page_2)
        self.label_11.setObjectName(u"label_11")

        self.horizontalLayout_5.addWidget(self.label_11)

        self.store_line_1 = QLineEdit(self.page_2)
        self.store_line_1.setObjectName(u"store_line_1")
        self.store_line_1.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_5.addWidget(self.store_line_1)


        self.horizontalLayout_17.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_16 = QLabel(self.page_2)
        self.label_16.setObjectName(u"label_16")

        self.horizontalLayout_6.addWidget(self.label_16)

        self.store_line_7 = QLineEdit(self.page_2)
        self.store_line_7.setObjectName(u"store_line_7")
        self.store_line_7.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_6.addWidget(self.store_line_7)


        self.horizontalLayout_17.addLayout(self.horizontalLayout_6)


        self.verticalLayout_7.addLayout(self.horizontalLayout_17)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_12 = QLabel(self.page_2)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_7.addWidget(self.label_12)

        self.store_line_2 = QLineEdit(self.page_2)
        self.store_line_2.setObjectName(u"store_line_2")
        self.store_line_2.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_7.addWidget(self.store_line_2)


        self.horizontalLayout_18.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_18 = QLabel(self.page_2)
        self.label_18.setObjectName(u"label_18")

        self.horizontalLayout_8.addWidget(self.label_18)

        self.store_line_8 = QLineEdit(self.page_2)
        self.store_line_8.setObjectName(u"store_line_8")
        self.store_line_8.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_8.addWidget(self.store_line_8)


        self.horizontalLayout_18.addLayout(self.horizontalLayout_8)


        self.verticalLayout_7.addLayout(self.horizontalLayout_18)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_17 = QLabel(self.page_2)
        self.label_17.setObjectName(u"label_17")

        self.horizontalLayout_9.addWidget(self.label_17)

        self.store_line_3 = QLineEdit(self.page_2)
        self.store_line_3.setObjectName(u"store_line_3")
        self.store_line_3.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_9.addWidget(self.store_line_3)


        self.horizontalLayout_19.addLayout(self.horizontalLayout_9)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_19 = QLabel(self.page_2)
        self.label_19.setObjectName(u"label_19")

        self.horizontalLayout_13.addWidget(self.label_19)

        self.store_line_9 = QLineEdit(self.page_2)
        self.store_line_9.setObjectName(u"store_line_9")
        self.store_line_9.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_13.addWidget(self.store_line_9)


        self.horizontalLayout_19.addLayout(self.horizontalLayout_13)


        self.verticalLayout_7.addLayout(self.horizontalLayout_19)

        self.horizontalLayout_20 = QHBoxLayout()
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_13 = QLabel(self.page_2)
        self.label_13.setObjectName(u"label_13")

        self.horizontalLayout_10.addWidget(self.label_13)

        self.store_line_4 = QLineEdit(self.page_2)
        self.store_line_4.setObjectName(u"store_line_4")
        self.store_line_4.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_10.addWidget(self.store_line_4)


        self.horizontalLayout_20.addLayout(self.horizontalLayout_10)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.label_20 = QLabel(self.page_2)
        self.label_20.setObjectName(u"label_20")

        self.horizontalLayout_14.addWidget(self.label_20)

        self.store_line_10 = QLineEdit(self.page_2)
        self.store_line_10.setObjectName(u"store_line_10")
        self.store_line_10.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_14.addWidget(self.store_line_10)


        self.horizontalLayout_20.addLayout(self.horizontalLayout_14)


        self.verticalLayout_7.addLayout(self.horizontalLayout_20)

        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_14 = QLabel(self.page_2)
        self.label_14.setObjectName(u"label_14")

        self.horizontalLayout_11.addWidget(self.label_14)

        self.store_line_5 = QLineEdit(self.page_2)
        self.store_line_5.setObjectName(u"store_line_5")
        self.store_line_5.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_11.addWidget(self.store_line_5)


        self.horizontalLayout_21.addLayout(self.horizontalLayout_11)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.label_21 = QLabel(self.page_2)
        self.label_21.setObjectName(u"label_21")

        self.horizontalLayout_15.addWidget(self.label_21)

        self.store_line_11 = QLineEdit(self.page_2)
        self.store_line_11.setObjectName(u"store_line_11")
        self.store_line_11.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_15.addWidget(self.store_line_11)


        self.horizontalLayout_21.addLayout(self.horizontalLayout_15)


        self.verticalLayout_7.addLayout(self.horizontalLayout_21)

        self.horizontalLayout_22 = QHBoxLayout()
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_15 = QLabel(self.page_2)
        self.label_15.setObjectName(u"label_15")

        self.horizontalLayout_12.addWidget(self.label_15)

        self.store_line_6 = QLineEdit(self.page_2)
        self.store_line_6.setObjectName(u"store_line_6")
        self.store_line_6.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_12.addWidget(self.store_line_6)


        self.horizontalLayout_22.addLayout(self.horizontalLayout_12)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.label_22 = QLabel(self.page_2)
        self.label_22.setObjectName(u"label_22")

        self.horizontalLayout_16.addWidget(self.label_22)

        self.store_line_12 = QLineEdit(self.page_2)
        self.store_line_12.setObjectName(u"store_line_12")
        self.store_line_12.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_16.addWidget(self.store_line_12)


        self.horizontalLayout_22.addLayout(self.horizontalLayout_16)


        self.verticalLayout_7.addLayout(self.horizontalLayout_22)


        self.verticalLayout_8.addLayout(self.verticalLayout_7)

        self.horizontalLayout_23 = QHBoxLayout()
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.add_item_btn = QPushButton(self.page_2)
        self.add_item_btn.setObjectName(u"add_item_btn")
        self.add_item_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        icon15 = QIcon()
        icon15.addFile(u":/images/plus (1).png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.add_item_btn.setIcon(icon15)
        self.add_item_btn.setCheckable(True)
        self.add_item_btn.setAutoExclusive(True)

        self.horizontalLayout_23.addWidget(self.add_item_btn)

        self.view_items_btn = QPushButton(self.page_2)
        self.view_items_btn.setObjectName(u"view_items_btn")
        self.view_items_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.view_items_btn.setIcon(icon11)
        self.view_items_btn.setCheckable(True)
        self.view_items_btn.setAutoExclusive(True)

        self.horizontalLayout_23.addWidget(self.view_items_btn)

        self.remove_item_btn = QPushButton(self.page_2)
        self.remove_item_btn.setObjectName(u"remove_item_btn")
        self.remove_item_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: red;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}\n"
"")
        icon16 = QIcon()
        icon16.addFile(u":/images/minus.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.remove_item_btn.setIcon(icon16)
        self.remove_item_btn.setCheckable(True)
        self.remove_item_btn.setAutoExclusive(True)

        self.horizontalLayout_23.addWidget(self.remove_item_btn)


        self.verticalLayout_8.addLayout(self.horizontalLayout_23)

        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.store_table_search = QLineEdit(self.page_2)
        self.store_table_search.setObjectName(u"store_table_search")
        self.store_table_search.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_10.addWidget(self.store_table_search)

        self.store_table = QTableWidget(self.page_2)
        self.store_table.setObjectName(u"store_table")
        self.store_table.setStyleSheet(u"background-color: rgb(85, 85, 127);\n"
"color: rgb(0, 0, 0);")

        self.verticalLayout_10.addWidget(self.store_table)


        self.verticalLayout_8.addLayout(self.verticalLayout_10)


        self.verticalLayout_9.addLayout(self.verticalLayout_8)

        self.stackedWidget.addWidget(self.page_2)
        self.page_4 = QWidget()
        self.page_4.setObjectName(u"page_4")
        self.verticalLayout_22 = QVBoxLayout(self.page_4)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.verticalLayout_21 = QVBoxLayout()
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_17 = QVBoxLayout()
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.horizontalLayout_33 = QHBoxLayout()
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.label_34 = QLabel(self.page_4)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setMaximumSize(QSize(65, 65))
        self.label_34.setPixmap(QPixmap(u":/images/budget_11254129.png"))
        self.label_34.setScaledContents(True)

        self.horizontalLayout_33.addWidget(self.label_34)

        self.label_35 = QLabel(self.page_4)
        self.label_35.setObjectName(u"label_35")
        self.label_35.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_33.addWidget(self.label_35)


        self.verticalLayout_17.addLayout(self.horizontalLayout_33)

        self.label_36 = QLabel(self.page_4)
        self.label_36.setObjectName(u"label_36")
        self.label_36.setMaximumSize(QSize(16777215, 16777215))
        self.label_36.setStyleSheet(u"font: 350 italic 12pt \"Segoe UI\";")

        self.verticalLayout_17.addWidget(self.label_36)


        self.verticalLayout_21.addLayout(self.verticalLayout_17)

        self.verticalLayout_19 = QVBoxLayout()
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.label_45 = QLabel(self.page_4)
        self.label_45.setObjectName(u"label_45")
        self.label_45.setStyleSheet(u"font: 600 italic 18pt \"Segoe UI\";")

        self.verticalLayout_19.addWidget(self.label_45)

        self.verticalLayout_18 = QVBoxLayout()
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.horizontalLayout_34 = QHBoxLayout()
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.label_37 = QLabel(self.page_4)
        self.label_37.setObjectName(u"label_37")

        self.horizontalLayout_34.addWidget(self.label_37)

        self.report_line_1 = QLineEdit(self.page_4)
        self.report_line_1.setObjectName(u"report_line_1")
        self.report_line_1.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_34.addWidget(self.report_line_1)


        self.verticalLayout_18.addLayout(self.horizontalLayout_34)

        self.horizontalLayout_35 = QHBoxLayout()
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.label_38 = QLabel(self.page_4)
        self.label_38.setObjectName(u"label_38")

        self.horizontalLayout_35.addWidget(self.label_38)

        self.report_line_2 = QLineEdit(self.page_4)
        self.report_line_2.setObjectName(u"report_line_2")
        self.report_line_2.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_35.addWidget(self.report_line_2)


        self.verticalLayout_18.addLayout(self.horizontalLayout_35)

        self.horizontalLayout_36 = QHBoxLayout()
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.label_41 = QLabel(self.page_4)
        self.label_41.setObjectName(u"label_41")

        self.horizontalLayout_36.addWidget(self.label_41)

        self.report_line_3 = QLineEdit(self.page_4)
        self.report_line_3.setObjectName(u"report_line_3")
        self.report_line_3.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_36.addWidget(self.report_line_3)


        self.verticalLayout_18.addLayout(self.horizontalLayout_36)

        self.horizontalLayout_37 = QHBoxLayout()
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.label_39 = QLabel(self.page_4)
        self.label_39.setObjectName(u"label_39")

        self.horizontalLayout_37.addWidget(self.label_39)

        self.report_line_4 = QLineEdit(self.page_4)
        self.report_line_4.setObjectName(u"report_line_4")
        self.report_line_4.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_37.addWidget(self.report_line_4)


        self.verticalLayout_18.addLayout(self.horizontalLayout_37)

        self.horizontalLayout_38 = QHBoxLayout()
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.label_40 = QLabel(self.page_4)
        self.label_40.setObjectName(u"label_40")

        self.horizontalLayout_38.addWidget(self.label_40)

        self.report_line_5 = QLineEdit(self.page_4)
        self.report_line_5.setObjectName(u"report_line_5")
        self.report_line_5.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_38.addWidget(self.report_line_5)


        self.verticalLayout_18.addLayout(self.horizontalLayout_38)

        self.horizontalLayout_39 = QHBoxLayout()
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.label_42 = QLabel(self.page_4)
        self.label_42.setObjectName(u"label_42")

        self.horizontalLayout_39.addWidget(self.label_42)

        self.report_line_6 = QLineEdit(self.page_4)
        self.report_line_6.setObjectName(u"report_line_6")
        self.report_line_6.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_39.addWidget(self.report_line_6)


        self.verticalLayout_18.addLayout(self.horizontalLayout_39)

        self.horizontalLayout_41 = QHBoxLayout()
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.label_43 = QLabel(self.page_4)
        self.label_43.setObjectName(u"label_43")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.label_43.sizePolicy().hasHeightForWidth())
        self.label_43.setSizePolicy(sizePolicy2)

        self.horizontalLayout_41.addWidget(self.label_43)

        self.report_line_7 = QComboBox(self.page_4)
        self.report_line_7.addItem("")
        self.report_line_7.addItem("")
        self.report_line_7.addItem("")
        self.report_line_7.addItem("")
        self.report_line_7.setObjectName(u"report_line_7")
        self.report_line_7.setStyleSheet(u"background-color: rgb(0, 0, 0);\n"
"color: rgb(255, 255, 255);")

        self.horizontalLayout_41.addWidget(self.report_line_7)


        self.verticalLayout_18.addLayout(self.horizontalLayout_41)

        self.horizontalLayout_40 = QHBoxLayout()
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.label_44 = QLabel(self.page_4)
        self.label_44.setObjectName(u"label_44")

        self.horizontalLayout_40.addWidget(self.label_44)

        self.report_line_8 = QLineEdit(self.page_4)
        self.report_line_8.setObjectName(u"report_line_8")
        self.report_line_8.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_40.addWidget(self.report_line_8)


        self.verticalLayout_18.addLayout(self.horizontalLayout_40)


        self.verticalLayout_19.addLayout(self.verticalLayout_18)


        self.verticalLayout_21.addLayout(self.verticalLayout_19)

        self.horizontalLayout_42 = QHBoxLayout()
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.add_report_btn = QPushButton(self.page_4)
        self.add_report_btn.setObjectName(u"add_report_btn")
        self.add_report_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.add_report_btn.setIcon(icon15)
        self.add_report_btn.setCheckable(True)
        self.add_report_btn.setAutoExclusive(True)

        self.horizontalLayout_42.addWidget(self.add_report_btn)

        self.view_reports_btn = QPushButton(self.page_4)
        self.view_reports_btn.setObjectName(u"view_reports_btn")
        self.view_reports_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.view_reports_btn.setIcon(icon12)
        self.view_reports_btn.setIconSize(QSize(30, 30))
        self.view_reports_btn.setCheckable(True)
        self.view_reports_btn.setAutoExclusive(True)

        self.horizontalLayout_42.addWidget(self.view_reports_btn)

        self.remove_report_btn = QPushButton(self.page_4)
        self.remove_report_btn.setObjectName(u"remove_report_btn")
        self.remove_report_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: red;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.remove_report_btn.setIcon(icon14)
        self.remove_report_btn.setCheckable(True)
        self.remove_report_btn.setAutoExclusive(True)

        self.horizontalLayout_42.addWidget(self.remove_report_btn)


        self.verticalLayout_21.addLayout(self.horizontalLayout_42)

        self.verticalLayout_20 = QVBoxLayout()
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.report_search_line = QLineEdit(self.page_4)
        self.report_search_line.setObjectName(u"report_search_line")
        self.report_search_line.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_20.addWidget(self.report_search_line)

        self.report_table = QTableWidget(self.page_4)
        self.report_table.setObjectName(u"report_table")
        self.report_table.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(85, 85, 127);")

        self.verticalLayout_20.addWidget(self.report_table)


        self.verticalLayout_21.addLayout(self.verticalLayout_20)


        self.verticalLayout_22.addLayout(self.verticalLayout_21)

        self.stackedWidget.addWidget(self.page_4)
        self.page_5 = QWidget()
        self.page_5.setObjectName(u"page_5")
        self.verticalLayout_27 = QVBoxLayout(self.page_5)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.verticalLayout_26 = QVBoxLayout()
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.verticalLayout_23 = QVBoxLayout()
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.horizontalLayout_43 = QHBoxLayout()
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.label_46 = QLabel(self.page_5)
        self.label_46.setObjectName(u"label_46")
        self.label_46.setMaximumSize(QSize(65, 65))
        self.label_46.setPixmap(QPixmap(u":/images/financessmall2.png"))
        self.label_46.setScaledContents(True)

        self.horizontalLayout_43.addWidget(self.label_46)

        self.label_47 = QLabel(self.page_5)
        self.label_47.setObjectName(u"label_47")
        self.label_47.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_43.addWidget(self.label_47)


        self.verticalLayout_23.addLayout(self.horizontalLayout_43)

        self.label_48 = QLabel(self.page_5)
        self.label_48.setObjectName(u"label_48")
        self.label_48.setMaximumSize(QSize(16777215, 16777215))
        self.label_48.setStyleSheet(u"font: 350 italic 12pt \"Segoe UI\";")

        self.verticalLayout_23.addWidget(self.label_48)


        self.verticalLayout_26.addLayout(self.verticalLayout_23)

        self.verticalLayout_24 = QVBoxLayout()
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.label_49 = QLabel(self.page_5)
        self.label_49.setObjectName(u"label_49")
        self.label_49.setStyleSheet(u"font: 600 italic 18pt \"Segoe UI\";")

        self.verticalLayout_24.addWidget(self.label_49)

        self.horizontalLayout_44 = QHBoxLayout()
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.label_50 = QLabel(self.page_5)
        self.label_50.setObjectName(u"label_50")

        self.horizontalLayout_44.addWidget(self.label_50)

        self.budget_line_1 = QLineEdit(self.page_5)
        self.budget_line_1.setObjectName(u"budget_line_1")
        self.budget_line_1.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_44.addWidget(self.budget_line_1)


        self.verticalLayout_24.addLayout(self.horizontalLayout_44)

        self.horizontalLayout_45 = QHBoxLayout()
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.label_51 = QLabel(self.page_5)
        self.label_51.setObjectName(u"label_51")

        self.horizontalLayout_45.addWidget(self.label_51)

        self.budget_line_2 = QLineEdit(self.page_5)
        self.budget_line_2.setObjectName(u"budget_line_2")
        self.budget_line_2.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_45.addWidget(self.budget_line_2)


        self.verticalLayout_24.addLayout(self.horizontalLayout_45)

        self.horizontalLayout_46 = QHBoxLayout()
        self.horizontalLayout_46.setObjectName(u"horizontalLayout_46")
        self.label_52 = QLabel(self.page_5)
        self.label_52.setObjectName(u"label_52")

        self.horizontalLayout_46.addWidget(self.label_52)

        self.budget_line_3 = QLineEdit(self.page_5)
        self.budget_line_3.setObjectName(u"budget_line_3")
        self.budget_line_3.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_46.addWidget(self.budget_line_3)


        self.verticalLayout_24.addLayout(self.horizontalLayout_46)

        self.horizontalLayout_47 = QHBoxLayout()
        self.horizontalLayout_47.setObjectName(u"horizontalLayout_47")
        self.label_53 = QLabel(self.page_5)
        self.label_53.setObjectName(u"label_53")

        self.horizontalLayout_47.addWidget(self.label_53)

        self.budget_line_4 = QLineEdit(self.page_5)
        self.budget_line_4.setObjectName(u"budget_line_4")
        self.budget_line_4.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_47.addWidget(self.budget_line_4)


        self.verticalLayout_24.addLayout(self.horizontalLayout_47)

        self.horizontalLayout_48 = QHBoxLayout()
        self.horizontalLayout_48.setObjectName(u"horizontalLayout_48")
        self.label_54 = QLabel(self.page_5)
        self.label_54.setObjectName(u"label_54")

        self.horizontalLayout_48.addWidget(self.label_54)

        self.budget_line_5 = QLineEdit(self.page_5)
        self.budget_line_5.setObjectName(u"budget_line_5")
        self.budget_line_5.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_48.addWidget(self.budget_line_5)


        self.verticalLayout_24.addLayout(self.horizontalLayout_48)

        self.horizontalLayout_49 = QHBoxLayout()
        self.horizontalLayout_49.setObjectName(u"horizontalLayout_49")
        self.label_55 = QLabel(self.page_5)
        self.label_55.setObjectName(u"label_55")

        self.horizontalLayout_49.addWidget(self.label_55)

        self.budget_line_6 = QLineEdit(self.page_5)
        self.budget_line_6.setObjectName(u"budget_line_6")
        self.budget_line_6.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_49.addWidget(self.budget_line_6)


        self.verticalLayout_24.addLayout(self.horizontalLayout_49)


        self.verticalLayout_26.addLayout(self.verticalLayout_24)

        self.horizontalLayout_50 = QHBoxLayout()
        self.horizontalLayout_50.setObjectName(u"horizontalLayout_50")
        self.add_budget_btn = QPushButton(self.page_5)
        self.add_budget_btn.setObjectName(u"add_budget_btn")
        self.add_budget_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.add_budget_btn.setIcon(icon13)
        self.add_budget_btn.setCheckable(True)
        self.add_budget_btn.setAutoExclusive(True)

        self.horizontalLayout_50.addWidget(self.add_budget_btn)

        self.view_budgets_btn = QPushButton(self.page_5)
        self.view_budgets_btn.setObjectName(u"view_budgets_btn")
        self.view_budgets_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.view_budgets_btn.setIcon(icon11)
        self.view_budgets_btn.setIconSize(QSize(30, 30))
        self.view_budgets_btn.setCheckable(True)
        self.view_budgets_btn.setAutoExclusive(True)

        self.horizontalLayout_50.addWidget(self.view_budgets_btn)

        self.remove_budget_btn = QPushButton(self.page_5)
        self.remove_budget_btn.setObjectName(u"remove_budget_btn")
        self.remove_budget_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: red;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.remove_budget_btn.setIcon(icon16)
        self.remove_budget_btn.setCheckable(True)
        self.remove_budget_btn.setAutoExclusive(True)

        self.horizontalLayout_50.addWidget(self.remove_budget_btn)


        self.verticalLayout_26.addLayout(self.horizontalLayout_50)

        self.verticalLayout_25 = QVBoxLayout()
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.budget_search_line = QLineEdit(self.page_5)
        self.budget_search_line.setObjectName(u"budget_search_line")
        self.budget_search_line.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_25.addWidget(self.budget_search_line)

        self.budget_table = QTableWidget(self.page_5)
        self.budget_table.setObjectName(u"budget_table")
        self.budget_table.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(85, 85, 127);")

        self.verticalLayout_25.addWidget(self.budget_table)


        self.verticalLayout_26.addLayout(self.verticalLayout_25)


        self.verticalLayout_27.addLayout(self.verticalLayout_26)

        self.stackedWidget.addWidget(self.page_5)
        self.page_6 = QWidget()
        self.page_6.setObjectName(u"page_6")
        self.verticalLayout_32 = QVBoxLayout(self.page_6)
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.verticalLayout_31 = QVBoxLayout()
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.verticalLayout_28 = QVBoxLayout()
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.horizontalLayout_51 = QHBoxLayout()
        self.horizontalLayout_51.setObjectName(u"horizontalLayout_51")
        self.label_56 = QLabel(self.page_6)
        self.label_56.setObjectName(u"label_56")
        self.label_56.setMaximumSize(QSize(65, 65))
        self.label_56.setPixmap(QPixmap(u":/images/Webiconset-E-Commerce-Secure-payment.128.png"))
        self.label_56.setScaledContents(True)

        self.horizontalLayout_51.addWidget(self.label_56)

        self.label_57 = QLabel(self.page_6)
        self.label_57.setObjectName(u"label_57")
        self.label_57.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_51.addWidget(self.label_57)


        self.verticalLayout_28.addLayout(self.horizontalLayout_51)

        self.label_58 = QLabel(self.page_6)
        self.label_58.setObjectName(u"label_58")
        self.label_58.setMaximumSize(QSize(16777215, 16777215))
        self.label_58.setStyleSheet(u"font: 350 italic 12pt \"Segoe UI\";")

        self.verticalLayout_28.addWidget(self.label_58)


        self.verticalLayout_31.addLayout(self.verticalLayout_28)

        self.verticalLayout_29 = QVBoxLayout()
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.label_59 = QLabel(self.page_6)
        self.label_59.setObjectName(u"label_59")
        self.label_59.setStyleSheet(u"font: 600 italic 18pt \"Segoe UI\";")

        self.verticalLayout_29.addWidget(self.label_59)

        self.horizontalLayout_59 = QHBoxLayout()
        self.horizontalLayout_59.setObjectName(u"horizontalLayout_59")
        self.label_67 = QLabel(self.page_6)
        self.label_67.setObjectName(u"label_67")

        self.horizontalLayout_59.addWidget(self.label_67)

        self.transaction_line_8 = QLineEdit(self.page_6)
        self.transaction_line_8.setObjectName(u"transaction_line_8")
        self.transaction_line_8.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_59.addWidget(self.transaction_line_8)


        self.verticalLayout_29.addLayout(self.horizontalLayout_59)

        self.horizontalLayout_53 = QHBoxLayout()
        self.horizontalLayout_53.setObjectName(u"horizontalLayout_53")
        self.label_60 = QLabel(self.page_6)
        self.label_60.setObjectName(u"label_60")

        self.horizontalLayout_53.addWidget(self.label_60)

        self.transaction_line_1 = QLineEdit(self.page_6)
        self.transaction_line_1.setObjectName(u"transaction_line_1")
        self.transaction_line_1.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_53.addWidget(self.transaction_line_1)


        self.verticalLayout_29.addLayout(self.horizontalLayout_53)

        self.horizontalLayout_54 = QHBoxLayout()
        self.horizontalLayout_54.setObjectName(u"horizontalLayout_54")
        self.label_61 = QLabel(self.page_6)
        self.label_61.setObjectName(u"label_61")

        self.horizontalLayout_54.addWidget(self.label_61)

        self.transaction_line_2 = QLineEdit(self.page_6)
        self.transaction_line_2.setObjectName(u"transaction_line_2")
        self.transaction_line_2.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_54.addWidget(self.transaction_line_2)


        self.verticalLayout_29.addLayout(self.horizontalLayout_54)

        self.horizontalLayout_55 = QHBoxLayout()
        self.horizontalLayout_55.setObjectName(u"horizontalLayout_55")
        self.label_62 = QLabel(self.page_6)
        self.label_62.setObjectName(u"label_62")

        self.horizontalLayout_55.addWidget(self.label_62)

        self.transaction_line_3 = QLineEdit(self.page_6)
        self.transaction_line_3.setObjectName(u"transaction_line_3")
        self.transaction_line_3.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_55.addWidget(self.transaction_line_3)


        self.verticalLayout_29.addLayout(self.horizontalLayout_55)

        self.horizontalLayout_56 = QHBoxLayout()
        self.horizontalLayout_56.setObjectName(u"horizontalLayout_56")
        self.label_63 = QLabel(self.page_6)
        self.label_63.setObjectName(u"label_63")

        self.horizontalLayout_56.addWidget(self.label_63)

        self.transaction_line_4 = QLineEdit(self.page_6)
        self.transaction_line_4.setObjectName(u"transaction_line_4")
        self.transaction_line_4.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_56.addWidget(self.transaction_line_4)


        self.verticalLayout_29.addLayout(self.horizontalLayout_56)

        self.horizontalLayout_57 = QHBoxLayout()
        self.horizontalLayout_57.setObjectName(u"horizontalLayout_57")
        self.label_64 = QLabel(self.page_6)
        self.label_64.setObjectName(u"label_64")

        self.horizontalLayout_57.addWidget(self.label_64)

        self.transaction_line_5 = QLineEdit(self.page_6)
        self.transaction_line_5.setObjectName(u"transaction_line_5")
        self.transaction_line_5.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_57.addWidget(self.transaction_line_5)


        self.verticalLayout_29.addLayout(self.horizontalLayout_57)

        self.horizontalLayout_52 = QHBoxLayout()
        self.horizontalLayout_52.setObjectName(u"horizontalLayout_52")
        self.label_65 = QLabel(self.page_6)
        self.label_65.setObjectName(u"label_65")
        sizePolicy2.setHeightForWidth(self.label_65.sizePolicy().hasHeightForWidth())
        self.label_65.setSizePolicy(sizePolicy2)

        self.horizontalLayout_52.addWidget(self.label_65)

        self.transaction_line_6 = QComboBox(self.page_6)
        self.transaction_line_6.addItem("")
        self.transaction_line_6.addItem("")
        self.transaction_line_6.addItem("")
        self.transaction_line_6.addItem("")
        self.transaction_line_6.addItem("")
        self.transaction_line_6.setObjectName(u"transaction_line_6")
        self.transaction_line_6.setStyleSheet(u"color: rgb(255, 255, 255);\n"
"background-color: rgb(0, 0, 0);")

        self.horizontalLayout_52.addWidget(self.transaction_line_6)


        self.verticalLayout_29.addLayout(self.horizontalLayout_52)

        self.horizontalLayout_58 = QHBoxLayout()
        self.horizontalLayout_58.setObjectName(u"horizontalLayout_58")
        self.label_66 = QLabel(self.page_6)
        self.label_66.setObjectName(u"label_66")

        self.horizontalLayout_58.addWidget(self.label_66)

        self.transaction_line_7 = QLineEdit(self.page_6)
        self.transaction_line_7.setObjectName(u"transaction_line_7")
        self.transaction_line_7.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_58.addWidget(self.transaction_line_7)


        self.verticalLayout_29.addLayout(self.horizontalLayout_58)


        self.verticalLayout_31.addLayout(self.verticalLayout_29)

        self.horizontalLayout_60 = QHBoxLayout()
        self.horizontalLayout_60.setObjectName(u"horizontalLayout_60")
        self.add_transaction_btn = QPushButton(self.page_6)
        self.add_transaction_btn.setObjectName(u"add_transaction_btn")
        self.add_transaction_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.add_transaction_btn.setIcon(icon15)
        self.add_transaction_btn.setCheckable(True)
        self.add_transaction_btn.setAutoExclusive(True)

        self.horizontalLayout_60.addWidget(self.add_transaction_btn)

        self.view_transactions_btn = QPushButton(self.page_6)
        self.view_transactions_btn.setObjectName(u"view_transactions_btn")
        self.view_transactions_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.view_transactions_btn.setIcon(icon12)
        self.view_transactions_btn.setIconSize(QSize(30, 30))
        self.view_transactions_btn.setCheckable(True)
        self.view_transactions_btn.setAutoExclusive(True)

        self.horizontalLayout_60.addWidget(self.view_transactions_btn)

        self.remove_transaction_btn = QPushButton(self.page_6)
        self.remove_transaction_btn.setObjectName(u"remove_transaction_btn")
        self.remove_transaction_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: red;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.remove_transaction_btn.setIcon(icon14)
        self.remove_transaction_btn.setCheckable(True)
        self.remove_transaction_btn.setAutoExclusive(True)

        self.horizontalLayout_60.addWidget(self.remove_transaction_btn)


        self.verticalLayout_31.addLayout(self.horizontalLayout_60)

        self.verticalLayout_30 = QVBoxLayout()
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.search_transaction_line = QLineEdit(self.page_6)
        self.search_transaction_line.setObjectName(u"search_transaction_line")
        self.search_transaction_line.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_30.addWidget(self.search_transaction_line)

        self.transaction_table = QTableWidget(self.page_6)
        self.transaction_table.setObjectName(u"transaction_table")
        self.transaction_table.setStyleSheet(u"background-color: rgb(85, 85, 127);\n"
"color: rgb(0, 0, 0);")

        self.verticalLayout_30.addWidget(self.transaction_table)


        self.verticalLayout_31.addLayout(self.verticalLayout_30)


        self.verticalLayout_32.addLayout(self.verticalLayout_31)

        self.stackedWidget.addWidget(self.page_6)
        self.page_7 = QWidget()
        self.page_7.setObjectName(u"page_7")
        self.verticalLayout_37 = QVBoxLayout(self.page_7)
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.verticalLayout_36 = QVBoxLayout()
        self.verticalLayout_36.setObjectName(u"verticalLayout_36")
        self.verticalLayout_33 = QVBoxLayout()
        self.verticalLayout_33.setObjectName(u"verticalLayout_33")
        self.horizontalLayout_61 = QHBoxLayout()
        self.horizontalLayout_61.setObjectName(u"horizontalLayout_61")
        self.label_68 = QLabel(self.page_7)
        self.label_68.setObjectName(u"label_68")
        self.label_68.setMaximumSize(QSize(65, 65))
        self.label_68.setPixmap(QPixmap(u":/images/budget_11254310.png"))
        self.label_68.setScaledContents(True)

        self.horizontalLayout_61.addWidget(self.label_68)

        self.label_69 = QLabel(self.page_7)
        self.label_69.setObjectName(u"label_69")
        self.label_69.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_61.addWidget(self.label_69)


        self.verticalLayout_33.addLayout(self.horizontalLayout_61)

        self.label_70 = QLabel(self.page_7)
        self.label_70.setObjectName(u"label_70")
        self.label_70.setMaximumSize(QSize(16777215, 16777215))
        self.label_70.setStyleSheet(u"font: 350 italic 12pt \"Segoe UI\";")

        self.verticalLayout_33.addWidget(self.label_70)


        self.verticalLayout_36.addLayout(self.verticalLayout_33)

        self.verticalLayout_34 = QVBoxLayout()
        self.verticalLayout_34.setObjectName(u"verticalLayout_34")
        self.label_71 = QLabel(self.page_7)
        self.label_71.setObjectName(u"label_71")
        self.label_71.setStyleSheet(u"font: 600 italic 18pt \"Segoe UI\";")

        self.verticalLayout_34.addWidget(self.label_71)

        self.horizontalLayout_67 = QHBoxLayout()
        self.horizontalLayout_67.setObjectName(u"horizontalLayout_67")
        self.label_72 = QLabel(self.page_7)
        self.label_72.setObjectName(u"label_72")

        self.horizontalLayout_67.addWidget(self.label_72)

        self.expense_line_1 = QLineEdit(self.page_7)
        self.expense_line_1.setObjectName(u"expense_line_1")
        self.expense_line_1.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_67.addWidget(self.expense_line_1)


        self.verticalLayout_34.addLayout(self.horizontalLayout_67)

        self.horizontalLayout_66 = QHBoxLayout()
        self.horizontalLayout_66.setObjectName(u"horizontalLayout_66")
        self.label_73 = QLabel(self.page_7)
        self.label_73.setObjectName(u"label_73")

        self.horizontalLayout_66.addWidget(self.label_73)

        self.expense_line_2 = QLineEdit(self.page_7)
        self.expense_line_2.setObjectName(u"expense_line_2")
        self.expense_line_2.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_66.addWidget(self.expense_line_2)


        self.verticalLayout_34.addLayout(self.horizontalLayout_66)

        self.horizontalLayout_62 = QHBoxLayout()
        self.horizontalLayout_62.setObjectName(u"horizontalLayout_62")
        self.label_77 = QLabel(self.page_7)
        self.label_77.setObjectName(u"label_77")

        self.horizontalLayout_62.addWidget(self.label_77)

        self.expense_line_6 = QLineEdit(self.page_7)
        self.expense_line_6.setObjectName(u"expense_line_6")
        self.expense_line_6.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_62.addWidget(self.expense_line_6)


        self.verticalLayout_34.addLayout(self.horizontalLayout_62)

        self.horizontalLayout_65 = QHBoxLayout()
        self.horizontalLayout_65.setObjectName(u"horizontalLayout_65")
        self.label_74 = QLabel(self.page_7)
        self.label_74.setObjectName(u"label_74")

        self.horizontalLayout_65.addWidget(self.label_74)

        self.expense_line_3 = QLineEdit(self.page_7)
        self.expense_line_3.setObjectName(u"expense_line_3")
        self.expense_line_3.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_65.addWidget(self.expense_line_3)


        self.verticalLayout_34.addLayout(self.horizontalLayout_65)

        self.horizontalLayout_64 = QHBoxLayout()
        self.horizontalLayout_64.setObjectName(u"horizontalLayout_64")
        self.label_75 = QLabel(self.page_7)
        self.label_75.setObjectName(u"label_75")

        self.horizontalLayout_64.addWidget(self.label_75)

        self.expense_line_4 = QLineEdit(self.page_7)
        self.expense_line_4.setObjectName(u"expense_line_4")
        self.expense_line_4.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_64.addWidget(self.expense_line_4)


        self.verticalLayout_34.addLayout(self.horizontalLayout_64)

        self.horizontalLayout_63 = QHBoxLayout()
        self.horizontalLayout_63.setObjectName(u"horizontalLayout_63")
        self.label_76 = QLabel(self.page_7)
        self.label_76.setObjectName(u"label_76")

        self.horizontalLayout_63.addWidget(self.label_76)

        self.expense_line_5 = QLineEdit(self.page_7)
        self.expense_line_5.setObjectName(u"expense_line_5")
        self.expense_line_5.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_63.addWidget(self.expense_line_5)


        self.verticalLayout_34.addLayout(self.horizontalLayout_63)


        self.verticalLayout_36.addLayout(self.verticalLayout_34)

        self.horizontalLayout_68 = QHBoxLayout()
        self.horizontalLayout_68.setObjectName(u"horizontalLayout_68")
        self.add_expense_btn = QPushButton(self.page_7)
        self.add_expense_btn.setObjectName(u"add_expense_btn")
        self.add_expense_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.add_expense_btn.setIcon(icon13)
        self.add_expense_btn.setCheckable(True)
        self.add_expense_btn.setAutoExclusive(True)

        self.horizontalLayout_68.addWidget(self.add_expense_btn)

        self.view_expenses_btn = QPushButton(self.page_7)
        self.view_expenses_btn.setObjectName(u"view_expenses_btn")
        self.view_expenses_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.view_expenses_btn.setIcon(icon11)
        self.view_expenses_btn.setIconSize(QSize(30, 30))
        self.view_expenses_btn.setCheckable(True)
        self.view_expenses_btn.setAutoExclusive(True)

        self.horizontalLayout_68.addWidget(self.view_expenses_btn)

        self.remove_expense_btn = QPushButton(self.page_7)
        self.remove_expense_btn.setObjectName(u"remove_expense_btn")
        self.remove_expense_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: red;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.remove_expense_btn.setIcon(icon16)
        self.remove_expense_btn.setCheckable(True)
        self.remove_expense_btn.setAutoExclusive(True)

        self.horizontalLayout_68.addWidget(self.remove_expense_btn)


        self.verticalLayout_36.addLayout(self.horizontalLayout_68)

        self.verticalLayout_35 = QVBoxLayout()
        self.verticalLayout_35.setObjectName(u"verticalLayout_35")
        self.expense_search_line = QLineEdit(self.page_7)
        self.expense_search_line.setObjectName(u"expense_search_line")
        self.expense_search_line.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_35.addWidget(self.expense_search_line)

        self.expense_table = QTableWidget(self.page_7)
        self.expense_table.setObjectName(u"expense_table")
        self.expense_table.setStyleSheet(u"color: rgb(0, 0, 0);\n"
"background-color: rgb(85, 85, 127);")

        self.verticalLayout_35.addWidget(self.expense_table)


        self.verticalLayout_36.addLayout(self.verticalLayout_35)


        self.verticalLayout_37.addLayout(self.verticalLayout_36)

        self.stackedWidget.addWidget(self.page_7)
        self.page_8 = QWidget()
        self.page_8.setObjectName(u"page_8")
        self.verticalLayout_42 = QVBoxLayout(self.page_8)
        self.verticalLayout_42.setObjectName(u"verticalLayout_42")
        self.verticalLayout_41 = QVBoxLayout()
        self.verticalLayout_41.setObjectName(u"verticalLayout_41")
        self.verticalLayout_38 = QVBoxLayout()
        self.verticalLayout_38.setObjectName(u"verticalLayout_38")
        self.horizontalLayout_69 = QHBoxLayout()
        self.horizontalLayout_69.setObjectName(u"horizontalLayout_69")
        self.label_78 = QLabel(self.page_8)
        self.label_78.setObjectName(u"label_78")
        self.label_78.setMaximumSize(QSize(65, 65))
        self.label_78.setPixmap(QPixmap(u":/images/Dryicons-Aesthetica-2-Shopping-cart-accept.128.png"))
        self.label_78.setScaledContents(True)

        self.horizontalLayout_69.addWidget(self.label_78)

        self.label_79 = QLabel(self.page_8)
        self.label_79.setObjectName(u"label_79")
        self.label_79.setStyleSheet(u"font: 600 italic 20pt \"Segoe UI\";")

        self.horizontalLayout_69.addWidget(self.label_79)


        self.verticalLayout_38.addLayout(self.horizontalLayout_69)

        self.label_80 = QLabel(self.page_8)
        self.label_80.setObjectName(u"label_80")
        self.label_80.setMaximumSize(QSize(16777215, 16777215))
        self.label_80.setStyleSheet(u"font: 350 italic 12pt \"Segoe UI\";")

        self.verticalLayout_38.addWidget(self.label_80)


        self.verticalLayout_41.addLayout(self.verticalLayout_38)

        self.verticalLayout_39 = QVBoxLayout()
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.label_81 = QLabel(self.page_8)
        self.label_81.setObjectName(u"label_81")
        self.label_81.setStyleSheet(u"font: 600 italic 18pt \"Segoe UI\";")

        self.verticalLayout_39.addWidget(self.label_81)

        self.horizontalLayout_76 = QHBoxLayout()
        self.horizontalLayout_76.setObjectName(u"horizontalLayout_76")
        self.label_82 = QLabel(self.page_8)
        self.label_82.setObjectName(u"label_82")

        self.horizontalLayout_76.addWidget(self.label_82)

        self.customer_line_1 = QLineEdit(self.page_8)
        self.customer_line_1.setObjectName(u"customer_line_1")
        self.customer_line_1.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_76.addWidget(self.customer_line_1)


        self.verticalLayout_39.addLayout(self.horizontalLayout_76)

        self.horizontalLayout_75 = QHBoxLayout()
        self.horizontalLayout_75.setObjectName(u"horizontalLayout_75")
        self.label_88 = QLabel(self.page_8)
        self.label_88.setObjectName(u"label_88")

        self.horizontalLayout_75.addWidget(self.label_88)

        self.customer_line_2 = QLineEdit(self.page_8)
        self.customer_line_2.setObjectName(u"customer_line_2")
        self.customer_line_2.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_75.addWidget(self.customer_line_2)


        self.verticalLayout_39.addLayout(self.horizontalLayout_75)

        self.horizontalLayout_70 = QHBoxLayout()
        self.horizontalLayout_70.setObjectName(u"horizontalLayout_70")
        self.label_87 = QLabel(self.page_8)
        self.label_87.setObjectName(u"label_87")

        self.horizontalLayout_70.addWidget(self.label_87)

        self.customer_line_7 = QLineEdit(self.page_8)
        self.customer_line_7.setObjectName(u"customer_line_7")
        self.customer_line_7.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_70.addWidget(self.customer_line_7)


        self.verticalLayout_39.addLayout(self.horizontalLayout_70)

        self.horizontalLayout_74 = QHBoxLayout()
        self.horizontalLayout_74.setObjectName(u"horizontalLayout_74")
        self.label_83 = QLabel(self.page_8)
        self.label_83.setObjectName(u"label_83")
        sizePolicy2.setHeightForWidth(self.label_83.sizePolicy().hasHeightForWidth())
        self.label_83.setSizePolicy(sizePolicy2)

        self.horizontalLayout_74.addWidget(self.label_83)

        self.customer_line_3 = QComboBox(self.page_8)
        self.customer_line_3.addItem("")
        self.customer_line_3.addItem("")
        self.customer_line_3.addItem("")
        self.customer_line_3.addItem("")
        self.customer_line_3.addItem("")
        self.customer_line_3.addItem("")
        self.customer_line_3.addItem("")
        self.customer_line_3.addItem("")
        self.customer_line_3.setObjectName(u"customer_line_3")
        self.customer_line_3.setStyleSheet(u"background-color: rgb(0, 0, 0);\n"
"color: rgb(255, 255, 255);")

        self.horizontalLayout_74.addWidget(self.customer_line_3)


        self.verticalLayout_39.addLayout(self.horizontalLayout_74)

        self.horizontalLayout_73 = QHBoxLayout()
        self.horizontalLayout_73.setObjectName(u"horizontalLayout_73")
        self.label_84 = QLabel(self.page_8)
        self.label_84.setObjectName(u"label_84")

        self.horizontalLayout_73.addWidget(self.label_84)

        self.customer_line_4 = QLineEdit(self.page_8)
        self.customer_line_4.setObjectName(u"customer_line_4")
        self.customer_line_4.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.horizontalLayout_73.addWidget(self.customer_line_4)


        self.verticalLayout_39.addLayout(self.horizontalLayout_73)

        self.horizontalLayout_72 = QHBoxLayout()
        self.horizontalLayout_72.setObjectName(u"horizontalLayout_72")
        self.label_85 = QLabel(self.page_8)
        self.label_85.setObjectName(u"label_85")
        sizePolicy2.setHeightForWidth(self.label_85.sizePolicy().hasHeightForWidth())
        self.label_85.setSizePolicy(sizePolicy2)

        self.horizontalLayout_72.addWidget(self.label_85)

        self.customer_line_5 = QComboBox(self.page_8)
        self.customer_line_5.addItem("")
        self.customer_line_5.addItem("")
        self.customer_line_5.addItem("")
        self.customer_line_5.addItem("")
        self.customer_line_5.addItem("")
        self.customer_line_5.addItem("")
        self.customer_line_5.setObjectName(u"customer_line_5")
        self.customer_line_5.setStyleSheet(u"color: rgb(255, 255, 255);\n"
"background-color: rgb(0, 0, 0);")

        self.horizontalLayout_72.addWidget(self.customer_line_5)


        self.verticalLayout_39.addLayout(self.horizontalLayout_72)

        self.horizontalLayout_71 = QHBoxLayout()
        self.horizontalLayout_71.setObjectName(u"horizontalLayout_71")
        self.label_86 = QLabel(self.page_8)
        self.label_86.setObjectName(u"label_86")
        sizePolicy2.setHeightForWidth(self.label_86.sizePolicy().hasHeightForWidth())
        self.label_86.setSizePolicy(sizePolicy2)

        self.horizontalLayout_71.addWidget(self.label_86)

        self.customer_line_6 = QComboBox(self.page_8)
        self.customer_line_6.addItem("")
        self.customer_line_6.addItem("")
        self.customer_line_6.addItem("")
        self.customer_line_6.addItem("")
        self.customer_line_6.addItem("")
        self.customer_line_6.addItem("")
        self.customer_line_6.addItem("")
        self.customer_line_6.setObjectName(u"customer_line_6")
        self.customer_line_6.setStyleSheet(u"color: rgb(255, 255, 255);\n"
"background-color: rgb(0, 0, 0);")

        self.horizontalLayout_71.addWidget(self.customer_line_6)


        self.verticalLayout_39.addLayout(self.horizontalLayout_71)


        self.verticalLayout_41.addLayout(self.verticalLayout_39)

        self.horizontalLayout_77 = QHBoxLayout()
        self.horizontalLayout_77.setObjectName(u"horizontalLayout_77")
        self.add_demand_btn = QPushButton(self.page_8)
        self.add_demand_btn.setObjectName(u"add_demand_btn")
        self.add_demand_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.add_demand_btn.setIcon(icon15)
        self.add_demand_btn.setCheckable(True)
        self.add_demand_btn.setAutoExclusive(True)

        self.horizontalLayout_77.addWidget(self.add_demand_btn)

        self.view_demands_btn = QPushButton(self.page_8)
        self.view_demands_btn.setObjectName(u"view_demands_btn")
        self.view_demands_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.view_demands_btn.setIcon(icon11)
        self.view_demands_btn.setIconSize(QSize(30, 30))
        self.view_demands_btn.setCheckable(True)
        self.view_demands_btn.setAutoExclusive(True)

        self.horizontalLayout_77.addWidget(self.view_demands_btn)

        self.remove_demand_btn = QPushButton(self.page_8)
        self.remove_demand_btn.setObjectName(u"remove_demand_btn")
        self.remove_demand_btn.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: red;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.remove_demand_btn.setIcon(icon14)
        self.remove_demand_btn.setCheckable(True)
        self.remove_demand_btn.setAutoExclusive(True)

        self.horizontalLayout_77.addWidget(self.remove_demand_btn)


        self.verticalLayout_41.addLayout(self.horizontalLayout_77)

        self.verticalLayout_40 = QVBoxLayout()
        self.verticalLayout_40.setObjectName(u"verticalLayout_40")
        self.customer_line_8 = QLineEdit(self.page_8)
        self.customer_line_8.setObjectName(u"customer_line_8")
        self.customer_line_8.setStyleSheet(u"QLineEdit{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #ccc;\n"
"border-radius: 5px;\n"
"}")

        self.verticalLayout_40.addWidget(self.customer_line_8)

        self.customer_table = QTableWidget(self.page_8)
        self.customer_table.setObjectName(u"customer_table")
        self.customer_table.setStyleSheet(u"background-color: rgb(85, 85, 127);\n"
"color: rgb(0, 0, 0);")

        self.verticalLayout_40.addWidget(self.customer_table)


        self.verticalLayout_41.addLayout(self.verticalLayout_40)


        self.verticalLayout_42.addLayout(self.verticalLayout_41)

        self.stackedWidget.addWidget(self.page_8)

        self.verticalLayout_13.addWidget(self.stackedWidget)


        self.gridLayout.addWidget(self.widget_4, 1, 2, 1, 1)

        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setStyleSheet(u"background-color: rgb(85, 85, 127);")
        self.verticalLayout_2 = QVBoxLayout(self.widget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label = QLabel(self.widget)
        self.label.setObjectName(u"label")
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)
        self.label.setMaximumSize(QSize(40, 40))
        self.label.setPixmap(QPixmap(u":/images/Custom-Icon-Design-Pretty-Office-11-Shop.512.png"))
        self.label.setScaledContents(True)

        self.verticalLayout_2.addWidget(self.label)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.dashboard_btn_1 = QPushButton(self.widget)
        self.dashboard_btn_1.setObjectName(u"dashboard_btn_1")
        self.dashboard_btn_1.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.dashboard_btn_1.setIcon(icon)
        self.dashboard_btn_1.setIconSize(QSize(30, 30))
        self.dashboard_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.dashboard_btn_1)

        self.store_btn_1 = QPushButton(self.widget)
        self.store_btn_1.setObjectName(u"store_btn_1")
        self.store_btn_1.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.store_btn_1.setIcon(icon1)
        self.store_btn_1.setIconSize(QSize(40, 40))
        self.store_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.store_btn_1)

        self.supplier_btn_1 = QPushButton(self.widget)
        self.supplier_btn_1.setObjectName(u"supplier_btn_1")
        self.supplier_btn_1.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.supplier_btn_1.setIcon(icon2)
        self.supplier_btn_1.setIconSize(QSize(40, 40))
        self.supplier_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.supplier_btn_1)

        self.report_btn_1 = QPushButton(self.widget)
        self.report_btn_1.setObjectName(u"report_btn_1")
        self.report_btn_1.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.report_btn_1.setIcon(icon3)
        self.report_btn_1.setIconSize(QSize(35, 35))
        self.report_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.report_btn_1)

        self.budget_btn_1 = QPushButton(self.widget)
        self.budget_btn_1.setObjectName(u"budget_btn_1")
        self.budget_btn_1.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.budget_btn_1.setIcon(icon4)
        self.budget_btn_1.setIconSize(QSize(35, 35))
        self.budget_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.budget_btn_1)

        self.transaction_btn_1 = QPushButton(self.widget)
        self.transaction_btn_1.setObjectName(u"transaction_btn_1")
        self.transaction_btn_1.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.transaction_btn_1.setIcon(icon5)
        self.transaction_btn_1.setIconSize(QSize(45, 45))
        self.transaction_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.transaction_btn_1)

        self.expenses_btn_1 = QPushButton(self.widget)
        self.expenses_btn_1.setObjectName(u"expenses_btn_1")
        self.expenses_btn_1.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.expenses_btn_1.setIcon(icon6)
        self.expenses_btn_1.setIconSize(QSize(35, 35))
        self.expenses_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.expenses_btn_1)

        self.customer_btn_1 = QPushButton(self.widget)
        self.customer_btn_1.setObjectName(u"customer_btn_1")
        self.customer_btn_1.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.customer_btn_1.setIcon(icon7)
        self.customer_btn_1.setIconSize(QSize(35, 35))
        self.customer_btn_1.setCheckable(True)

        self.verticalLayout.addWidget(self.customer_btn_1)


        self.verticalLayout_2.addLayout(self.verticalLayout)

        self.verticalSpacer = QSpacerItem(20, 52, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.pushButton_8 = QPushButton(self.widget)
        self.pushButton_8.setObjectName(u"pushButton_8")
        self.pushButton_8.setStyleSheet(u"QPushButton {\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #1E6FD9;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #174EA6;\n"
"}")
        self.pushButton_8.setIcon(icon8)
        self.pushButton_8.setIconSize(QSize(35, 35))
        self.pushButton_8.setCheckable(True)

        self.verticalLayout_2.addWidget(self.pushButton_8)


        self.gridLayout.addWidget(self.widget, 0, 0, 2, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        self.pushButton.toggled.connect(self.widget_2.setVisible)
        self.pushButton.toggled.connect(self.widget.setHidden)
        self.dashboard_btn_2.toggled.connect(self.dashboard_btn_1.setChecked)
        self.dashboard_btn_1.toggled.connect(self.dashboard_btn_2.setChecked)
        self.store_btn_1.toggled.connect(self.store_btn_2.setChecked)
        self.store_btn_2.toggled.connect(self.store_btn_1.setChecked)
        self.supplier_btn_2.toggled.connect(self.supplier_btn_1.setChecked)
        self.supplier_btn_1.toggled.connect(self.supplier_btn_2.setChecked)
        self.report_btn_1.toggled.connect(self.report_btn_2.setChecked)
        self.report_btn_2.toggled.connect(self.report_btn_1.setChecked)
        self.budget_btn_2.toggled.connect(self.budget_btn_1.setChecked)
        self.budget_btn_1.toggled.connect(self.budget_btn_2.setChecked)
        self.transaction_btn_2.toggled.connect(self.transaction_btn_1.setChecked)
        self.transaction_btn_1.toggled.connect(self.transaction_btn_2.setChecked)
        self.expenses_btn_2.toggled.connect(self.expenses_btn_1.setChecked)
        self.expenses_btn_1.toggled.connect(self.expenses_btn_2.setChecked)
        self.customer_btn_2.toggled.connect(self.customer_btn_1.setChecked)
        self.customer_btn_1.toggled.connect(self.customer_btn_2.setChecked)
        self.pushButton_8.toggled.connect(MainWindow.close)
        self.pushButton_17.toggled.connect(MainWindow.close)

        self.stackedWidget.setCurrentIndex(5)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_2.setText("")
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Shop", None))
        self.dashboard_btn_2.setText(QCoreApplication.translate("MainWindow", u"Dashboard", None))
        self.store_btn_2.setText(QCoreApplication.translate("MainWindow", u"Store", None))
        self.supplier_btn_2.setText(QCoreApplication.translate("MainWindow", u"Suppliers", None))
        self.report_btn_2.setText(QCoreApplication.translate("MainWindow", u"Report", None))
        self.budget_btn_2.setText(QCoreApplication.translate("MainWindow", u"Budget", None))
        self.transaction_btn_2.setText(QCoreApplication.translate("MainWindow", u"Transactions", None))
        self.expenses_btn_2.setText(QCoreApplication.translate("MainWindow", u"Expenses", None))
        self.customer_btn_2.setText(QCoreApplication.translate("MainWindow", u"Customer", None))
        self.pushButton_17.setText(QCoreApplication.translate("MainWindow", u"Sign Out", None))
        self.pushButton.setText("")
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Hello, Yasir", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Welcome To your App", None))
        self.pushButton_2.setText("")
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search Here", None))
        self.label_4.setText("")
        self.label_89.setText("")
        self.label_90.setText(QCoreApplication.translate("MainWindow", u"Dashboard", None))
        self.label_91.setText(QCoreApplication.translate("MainWindow", u"Welcome you at Customer Page", None))
        self.show_supplier_btn.setText(QCoreApplication.translate("MainWindow", u"Show Suppliers", None))
        self.show_report_btn.setText(QCoreApplication.translate("MainWindow", u"Show Reports", None))
        self.show_budget_btn.setText(QCoreApplication.translate("MainWindow", u"Show Budget", None))
        self.show_transactions_btn.setText(QCoreApplication.translate("MainWindow", u"Show Transactions", None))
        self.show_expenses_btn.setText(QCoreApplication.translate("MainWindow", u"Show Expenses", None))
        self.show_demands_bnt.setText(QCoreApplication.translate("MainWindow", u"Show Demands", None))
        self.show_store_btn.setText(QCoreApplication.translate("MainWindow", u"Show Store", None))
        self.label_23.setText("")
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"Supplier", None))
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"Welcome you at Supplier Page", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"Add a New Supplier", None))
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"Name:", None))
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"Supplier_ID:", None))
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"Product:", None))
        self.label_30.setText(QCoreApplication.translate("MainWindow", u"Phone#:", None))
        self.label_31.setText(QCoreApplication.translate("MainWindow", u"Email:", None))
        self.label_32.setText(QCoreApplication.translate("MainWindow", u"Address:", None))
        self.label_33.setText(QCoreApplication.translate("MainWindow", u"Review:", None))
        self.add_supplier_btn.setText(QCoreApplication.translate("MainWindow", u"Add Supplier", None))
        self.view_suppliers_btn.setText(QCoreApplication.translate("MainWindow", u"View Suppliers", None))
        self.remove_supplier_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Supplier", None))
        self.store_line_20.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search here using Supplier_ID", None))
        self.label_7.setText("")
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Store", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Welcome you at your Store", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Add a New Item", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Item_Name:", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"Cost_Price:", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Item_ID:", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Selling_Price:", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"Quantity:", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"Profit:", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Barcode:", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"Date:", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Supplier:", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"Time:", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Supplier_ID:", None))
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"Review:", None))
        self.add_item_btn.setText(QCoreApplication.translate("MainWindow", u"Add Item", None))
        self.view_items_btn.setText(QCoreApplication.translate("MainWindow", u"Veiw Items", None))
        self.remove_item_btn.setText(QCoreApplication.translate("MainWindow", u"Remove item", None))
        self.store_table_search.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search here using Item_ID", None))
        self.label_34.setText("")
        self.label_35.setText(QCoreApplication.translate("MainWindow", u"Report", None))
        self.label_36.setText(QCoreApplication.translate("MainWindow", u"Welcome you at Report Page", None))
        self.label_45.setText(QCoreApplication.translate("MainWindow", u"Generate a Final Report", None))
        self.label_37.setText(QCoreApplication.translate("MainWindow", u"Item_Name:", None))
        self.label_38.setText(QCoreApplication.translate("MainWindow", u"Item_ID:", None))
        self.label_41.setText(QCoreApplication.translate("MainWindow", u"Item_Sold:", None))
        self.report_line_3.setPlaceholderText(QCoreApplication.translate("MainWindow", u"e.g: 7", None))
        self.label_39.setText(QCoreApplication.translate("MainWindow", u"Purchase_Price:", None))
        self.label_40.setText(QCoreApplication.translate("MainWindow", u"Selling Price:", None))
        self.label_42.setText(QCoreApplication.translate("MainWindow", u"Profit:", None))
        self.label_43.setText(QCoreApplication.translate("MainWindow", u"Final_Result:", None))
        self.report_line_7.setItemText(0, QCoreApplication.translate("MainWindow", u"Select Final Result", None))
        self.report_line_7.setItemText(1, QCoreApplication.translate("MainWindow", u"Profit", None))
        self.report_line_7.setItemText(2, QCoreApplication.translate("MainWindow", u"Loss", None))
        self.report_line_7.setItemText(3, QCoreApplication.translate("MainWindow", u"BEP", None))

        self.label_44.setText(QCoreApplication.translate("MainWindow", u"Review:", None))
        self.add_report_btn.setText(QCoreApplication.translate("MainWindow", u"Add Report", None))
        self.view_reports_btn.setText(QCoreApplication.translate("MainWindow", u"View Reports", None))
        self.remove_report_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Report", None))
        self.report_search_line.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search here Using Item_ID", None))
        self.label_46.setText("")
        self.label_47.setText(QCoreApplication.translate("MainWindow", u"Budget", None))
        self.label_48.setText(QCoreApplication.translate("MainWindow", u"Welcome you at Budget Page", None))
        self.label_49.setText(QCoreApplication.translate("MainWindow", u"Add a New Budget", None))
        self.label_50.setText(QCoreApplication.translate("MainWindow", u"Budget_Type:", None))
        self.budget_line_1.setPlaceholderText(QCoreApplication.translate("MainWindow", u"e.g: footwear, crockery etc.", None))
        self.label_51.setText(QCoreApplication.translate("MainWindow", u"Budget_ID:", None))
        self.label_52.setText(QCoreApplication.translate("MainWindow", u"Current_Date:", None))
        self.label_53.setText(QCoreApplication.translate("MainWindow", u"Budget_Month:", None))
        self.label_54.setText(QCoreApplication.translate("MainWindow", u"Amount:", None))
        self.label_55.setText(QCoreApplication.translate("MainWindow", u"Remarks:", None))
        self.add_budget_btn.setText(QCoreApplication.translate("MainWindow", u"Add Budget", None))
        self.view_budgets_btn.setText(QCoreApplication.translate("MainWindow", u"View Budgets", None))
        self.remove_budget_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Budget", None))
        self.budget_search_line.setPlaceholderText(QCoreApplication.translate("MainWindow", u" Search here using Budget_ID", None))
        self.label_56.setText("")
        self.label_57.setText(QCoreApplication.translate("MainWindow", u"Transactions", None))
        self.label_58.setText(QCoreApplication.translate("MainWindow", u"Welcome you at Transaction Page", None))
        self.label_59.setText(QCoreApplication.translate("MainWindow", u"Add a New Transaction", None))
        self.label_67.setText(QCoreApplication.translate("MainWindow", u"Transaction_ID:", None))
        self.label_60.setText(QCoreApplication.translate("MainWindow", u"Transaction_For:", None))
        self.transaction_line_1.setPlaceholderText(QCoreApplication.translate("MainWindow", u"e.g: juice, eggs etc", None))
        self.label_61.setText(QCoreApplication.translate("MainWindow", u"From_Account:", None))
        self.label_62.setText(QCoreApplication.translate("MainWindow", u"To_Account:", None))
        self.label_63.setText(QCoreApplication.translate("MainWindow", u"Date:", None))
        self.label_64.setText(QCoreApplication.translate("MainWindow", u"Time:", None))
        self.label_65.setText(QCoreApplication.translate("MainWindow", u"Transaction_Type:", None))
        self.transaction_line_6.setItemText(0, QCoreApplication.translate("MainWindow", u"Select Transaction Type", None))
        self.transaction_line_6.setItemText(1, QCoreApplication.translate("MainWindow", u"Online", None))
        self.transaction_line_6.setItemText(2, QCoreApplication.translate("MainWindow", u"POS", None))
        self.transaction_line_6.setItemText(3, QCoreApplication.translate("MainWindow", u"Cash", None))
        self.transaction_line_6.setItemText(4, QCoreApplication.translate("MainWindow", u"Check", None))

        self.label_66.setText(QCoreApplication.translate("MainWindow", u"Amount:", None))
        self.add_transaction_btn.setText(QCoreApplication.translate("MainWindow", u"Add Transaction", None))
        self.view_transactions_btn.setText(QCoreApplication.translate("MainWindow", u"View Transactions", None))
        self.remove_transaction_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Transaction", None))
        self.search_transaction_line.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search here using Transaction_ID", None))
        self.label_68.setText("")
        self.label_69.setText(QCoreApplication.translate("MainWindow", u"Expenses", None))
        self.label_70.setText(QCoreApplication.translate("MainWindow", u"Welcome you at Expenses Page", None))
        self.label_71.setText(QCoreApplication.translate("MainWindow", u"Add a New Expense", None))
        self.label_72.setText(QCoreApplication.translate("MainWindow", u"Expense_Name:", None))
        self.expense_line_1.setPlaceholderText(QCoreApplication.translate("MainWindow", u"e.g: Jackets, juices etc.", None))
        self.label_73.setText(QCoreApplication.translate("MainWindow", u"Expense_Type:", None))
        self.expense_line_2.setPlaceholderText(QCoreApplication.translate("MainWindow", u"e.g: Food, Footwear etc.", None))
        self.label_77.setText(QCoreApplication.translate("MainWindow", u"Expense_ID:", None))
        self.label_74.setText(QCoreApplication.translate("MainWindow", u"Date:", None))
        self.label_75.setText(QCoreApplication.translate("MainWindow", u"Supplier:", None))
        self.label_76.setText(QCoreApplication.translate("MainWindow", u"Amount:", None))
        self.add_expense_btn.setText(QCoreApplication.translate("MainWindow", u"Add Expense", None))
        self.view_expenses_btn.setText(QCoreApplication.translate("MainWindow", u"View Expenses", None))
        self.remove_expense_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Expense", None))
        self.expense_search_line.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search here using Expense_ID", None))
        self.label_78.setText("")
        self.label_79.setText(QCoreApplication.translate("MainWindow", u"Customer", None))
        self.label_80.setText(QCoreApplication.translate("MainWindow", u"Welcome you at Customer Page", None))
        self.label_81.setText(QCoreApplication.translate("MainWindow", u"Add a New Customer Demand", None))
        self.label_82.setText(QCoreApplication.translate("MainWindow", u"Item_Name:", None))
        self.customer_line_1.setPlaceholderText(QCoreApplication.translate("MainWindow", u"e.g: Shoes, Icecream etc.", None))
        self.label_88.setText(QCoreApplication.translate("MainWindow", u"Item_Type:", None))
        self.customer_line_2.setPlaceholderText(QCoreApplication.translate("MainWindow", u"e.g: Food, Gymwear etc", None))
        self.label_87.setText(QCoreApplication.translate("MainWindow", u"Demand_ID:", None))
        self.label_83.setText(QCoreApplication.translate("MainWindow", u"Reason:", None))
        self.customer_line_3.setItemText(0, QCoreApplication.translate("MainWindow", u"Select reason for item's demand", None))
        self.customer_line_3.setItemText(1, QCoreApplication.translate("MainWindow", u"Quality", None))
        self.customer_line_3.setItemText(2, QCoreApplication.translate("MainWindow", u"Quantity", None))
        self.customer_line_3.setItemText(3, QCoreApplication.translate("MainWindow", u"Cheap", None))
        self.customer_line_3.setItemText(4, QCoreApplication.translate("MainWindow", u"Need", None))
        self.customer_line_3.setItemText(5, QCoreApplication.translate("MainWindow", u"Trend", None))
        self.customer_line_3.setItemText(6, QCoreApplication.translate("MainWindow", u"Signature item", None))
        self.customer_line_3.setItemText(7, QCoreApplication.translate("MainWindow", u"No Reason", None))

        self.label_84.setText(QCoreApplication.translate("MainWindow", u"Date:", None))
        self.label_85.setText(QCoreApplication.translate("MainWindow", u"Popularity_Level:", None))
        self.customer_line_5.setItemText(0, QCoreApplication.translate("MainWindow", u"Select popularity level", None))
        self.customer_line_5.setItemText(1, QCoreApplication.translate("MainWindow", u"Very high", None))
        self.customer_line_5.setItemText(2, QCoreApplication.translate("MainWindow", u"High", None))
        self.customer_line_5.setItemText(3, QCoreApplication.translate("MainWindow", u"Medium", None))
        self.customer_line_5.setItemText(4, QCoreApplication.translate("MainWindow", u"Low", None))
        self.customer_line_5.setItemText(5, QCoreApplication.translate("MainWindow", u"Very Low", None))

        self.label_86.setText(QCoreApplication.translate("MainWindow", u"Feedback:", None))
        self.customer_line_6.setItemText(0, QCoreApplication.translate("MainWindow", u"Select Rating", None))
        self.customer_line_6.setItemText(1, QCoreApplication.translate("MainWindow", u"Five Star", None))
        self.customer_line_6.setItemText(2, QCoreApplication.translate("MainWindow", u"Four Star", None))
        self.customer_line_6.setItemText(3, QCoreApplication.translate("MainWindow", u"Three Star", None))
        self.customer_line_6.setItemText(4, QCoreApplication.translate("MainWindow", u"Two Star", None))
        self.customer_line_6.setItemText(5, QCoreApplication.translate("MainWindow", u"One Star", None))
        self.customer_line_6.setItemText(6, QCoreApplication.translate("MainWindow", u"Very Bad", None))

        self.add_demand_btn.setText(QCoreApplication.translate("MainWindow", u"Add Demand", None))
        self.view_demands_btn.setText(QCoreApplication.translate("MainWindow", u"View Demands", None))
        self.remove_demand_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Demand", None))
        self.customer_line_8.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search here using Demand_ID", None))
        self.label.setText("")
        self.dashboard_btn_1.setText("")
        self.store_btn_1.setText("")
        self.supplier_btn_1.setText("")
        self.report_btn_1.setText("")
        self.budget_btn_1.setText("")
        self.transaction_btn_1.setText("")
        self.expenses_btn_1.setText("")
        self.customer_btn_1.setText("")
        self.pushButton_8.setText("")
    # retranslateUi

