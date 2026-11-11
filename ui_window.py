# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QButtonGroup, QFrame,
    QGraphicsView, QGroupBox, QHBoxLayout, QHeaderView,
    QLabel, QPushButton, QRadioButton, QSizePolicy,
    QSpacerItem, QSpinBox, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1120, 720)
        MainWindow.setStyleSheet(u"QWidget {\n"
"    font-family: \"Segoe UI\", Arial, sans-serif;\n"
"    font-size: 13px;\n"
"    color: #1e293b;\n"
"    background: #f8fafc;\n"
"}\n"
"QWidget#leftPanel {\n"
"    background: #f1f5f9;\n"
"    border-right: 1px solid #dbe3ee;\n"
"}\n"
"QWidget#rightPanel { background: #f8fafc; }\n"
"QLabel { color: #475569; }\n"
"QLabel#titleControlLabel, QLabel#resultsLabel { color: #0f172a; }\n"
"QGroupBox {\n"
"    background: #ffffff;\n"
"    border: 1px solid #dbe3ee;\n"
"    border-radius: 7px;\n"
"    margin-top: 10px;\n"
"    padding: 8px;\n"
"}\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    left: 10px;\n"
"    padding: 0 5px;\n"
"    color: #64748b;\n"
"    font-weight: 600;\n"
"}\n"
"QRadioButton { padding: 5px 4px; spacing: 8px; }\n"
"QRadioButton::indicator { width: 14px; height: 14px; }\n"
"QRadioButton::indicator:unchecked { border: 1px solid #94a3b8; border-radius: 7px; background: #ffffff; }\n"
"QRadioButton::indicator:checked { border: 4px solid #2563eb; border-radius: 7px; b"
                        "ackground: #ffffff; }\n"
"QSpinBox {\n"
"    background: #ffffff;\n"
"    border: 1px solid #cbd5e1;\n"
"    border-radius: 6px;\n"
"    padding: 6px 8px;\n"
"    color: #0f172a;\n"
"}\n"
"QSpinBox:hover { border-color: #94a3b8; }\n"
"QSpinBox:focus { border: 2px solid #2563eb; padding: 5px 7px; }\n"
"QPushButton#compare_button {\n"
"    background: #2563eb;\n"
"    color: #ffffff;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    font-weight: 600;\n"
"    padding: 11px 8px;\n"
"}\n"
"QPushButton#compare_button:hover { background: #1d4ed8; }\n"
"QPushButton#compare_button:pressed { background: #1e40af; }\n"
"QPushButton#exit_button {\n"
"    background: #ffffff;\n"
"    color: #475569;\n"
"    border: 1px solid #cbd5e1;\n"
"    border-radius: 6px;\n"
"    padding: 11px 8px;\n"
"}\n"
"QPushButton#exit_button:hover { background: #f1f5f9; border-color: #94a3b8; }\n"
"QGraphicsView {\n"
"    background: #ffffff;\n"
"    border: 1px solid #dbe3ee;\n"
"    border-radius: 8px;\n"
"}\n"
"QTableWidget {\n"
"   "
                        " background: #ffffff;\n"
"    alternate-background-color: #f8fafc;\n"
"    gridline-color: #e2e8f0;\n"
"    border: 1px solid #dbe3ee;\n"
"    border-radius: 8px;\n"
"    selection-background-color: #dbeafe;\n"
"    selection-color: #1e3a8a;\n"
"}\n"
"QTableWidget::item { padding: 8px; border-bottom: 1px solid #eef2f6; }\n"
"QHeaderView::section {\n"
"    background: #f1f5f9;\n"
"    color: #475569;\n"
"    border: none;\n"
"    border-bottom: 1px solid #dbe3ee;\n"
"    padding: 9px 8px;\n"
"    font-weight: 600;\n"
"}\n"
"QScrollBar:vertical { background: transparent; width: 10px; margin: 4px; }\n"
"QScrollBar::handle:vertical { background: #cbd5e1; border-radius: 5px; min-height: 24px; }\n"
"QScrollBar::handle:vertical:hover { background: #94a3b8; }\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }")
        self.horizontalLayoutMain = QHBoxLayout(MainWindow)
        self.horizontalLayoutMain.setSpacing(0)
        self.horizontalLayoutMain.setObjectName(u"horizontalLayoutMain")
        self.horizontalLayoutMain.setContentsMargins(0, 0, 0, 0)
        self.leftPanel = QWidget(MainWindow)
        self.leftPanel.setObjectName(u"leftPanel")
        self.leftPanel.setMinimumSize(QSize(240, 0))
        self.leftPanel.setMaximumSize(QSize(240, 16777215))
        self.verticalLayoutLeft = QVBoxLayout(self.leftPanel)
        self.verticalLayoutLeft.setSpacing(9)
        self.verticalLayoutLeft.setObjectName(u"verticalLayoutLeft")
        self.verticalLayoutLeft.setContentsMargins(18, 20, 18, 18)
        self.titleControlLabel = QLabel(self.leftPanel)
        self.titleControlLabel.setObjectName(u"titleControlLabel")
        self.titleControlLabel.setAlignment(Qt.AlignCenter)
        self.titleControlLabel.setStyleSheet(u"font-size: 16px; font-weight: 600; padding: 4px 0 10px 0;")

        self.verticalLayoutLeft.addWidget(self.titleControlLabel)

        self.labelArraySize = QLabel(self.leftPanel)
        self.labelArraySize.setObjectName(u"labelArraySize")
        self.labelArraySize.setStyleSheet(u"font-weight: 600;")

        self.verticalLayoutLeft.addWidget(self.labelArraySize)

        self.horizontalLayoutArraySize = QHBoxLayout()
        self.horizontalLayoutArraySize.setObjectName(u"horizontalLayoutArraySize")
        self.spinArraySize = QSpinBox(self.leftPanel)
        self.spinArraySize.setObjectName(u"spinArraySize")
        self.spinArraySize.setMinimumSize(QSize(90, 0))
        self.spinArraySize.setMinimum(-2147483647)
        self.spinArraySize.setMaximum(2147483647)
        self.spinArraySize.setValue(1000)

        self.horizontalLayoutArraySize.addWidget(self.spinArraySize)

        self.horizontalSpacerArraySize = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayoutArraySize.addItem(self.horizontalSpacerArraySize)


        self.verticalLayoutLeft.addLayout(self.horizontalLayoutArraySize)

        self.verticalSpacer1 = QSpacerItem(20, 8, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayoutLeft.addItem(self.verticalSpacer1)

        self.labelArrayType = QLabel(self.leftPanel)
        self.labelArrayType.setObjectName(u"labelArrayType")
        self.labelArrayType.setStyleSheet(u"font-weight: 600;")

        self.verticalLayoutLeft.addWidget(self.labelArrayType)

        self.unsorted_array_button = QRadioButton(self.leftPanel)
        self.selectionGroup = QButtonGroup(MainWindow)
        self.selectionGroup.setObjectName(u"selectionGroup")
        self.selectionGroup.setExclusive(True)
        self.selectionGroup.addButton(self.unsorted_array_button)
        self.unsorted_array_button.setObjectName(u"unsorted_array_button")
        self.unsorted_array_button.setChecked(False)

        self.verticalLayoutLeft.addWidget(self.unsorted_array_button)

        self.sorted_array_button = QRadioButton(self.leftPanel)
        self.selectionGroup.addButton(self.sorted_array_button)
        self.sorted_array_button.setObjectName(u"sorted_array_button")

        self.verticalLayoutLeft.addWidget(self.sorted_array_button)

        self.reverse_sorted_array_button = QRadioButton(self.leftPanel)
        self.selectionGroup.addButton(self.reverse_sorted_array_button)
        self.reverse_sorted_array_button.setObjectName(u"reverse_sorted_array_button")

        self.verticalLayoutLeft.addWidget(self.reverse_sorted_array_button)

        self.particaly_sorted_array_button = QRadioButton(self.leftPanel)
        self.selectionGroup.addButton(self.particaly_sorted_array_button)
        self.particaly_sorted_array_button.setObjectName(u"particaly_sorted_array_button")

        self.verticalLayoutLeft.addWidget(self.particaly_sorted_array_button)

        self.verticalSpacer2 = QSpacerItem(20, 8, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayoutLeft.addItem(self.verticalSpacer2)

        self.labelPartialPercent = QLabel(self.leftPanel)
        self.labelPartialPercent.setObjectName(u"labelPartialPercent")
        self.labelPartialPercent.setStyleSheet(u"font-weight: 600;")

        self.verticalLayoutLeft.addWidget(self.labelPartialPercent)

        self.horizontalLayoutPercent = QHBoxLayout()
        self.horizontalLayoutPercent.setObjectName(u"horizontalLayoutPercent")
        self.spinPartialPercent = QSpinBox(self.leftPanel)
        self.spinPartialPercent.setObjectName(u"spinPartialPercent")
        self.spinPartialPercent.setMinimumSize(QSize(50, 0))
        self.spinPartialPercent.setMinimum(0)
        self.spinPartialPercent.setMaximum(100)
        self.spinPartialPercent.setValue(0)

        self.horizontalLayoutPercent.addWidget(self.spinPartialPercent)

        self.horizontalSpacerPercent = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayoutPercent.addItem(self.horizontalSpacerPercent)


        self.verticalLayoutLeft.addLayout(self.horizontalLayoutPercent)

        self.errorsGroupBox = QGroupBox(self.leftPanel)
        self.errorsGroupBox.setObjectName(u"errorsGroupBox")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.errorsGroupBox.sizePolicy().hasHeightForWidth())
        self.errorsGroupBox.setSizePolicy(sizePolicy)
        self.verticalLayoutErrors = QVBoxLayout(self.errorsGroupBox)
        self.verticalLayoutErrors.setObjectName(u"verticalLayoutErrors")
        self.errors_label = QLabel(self.errorsGroupBox)
        self.errors_label.setObjectName(u"errors_label")
        self.errors_label.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)
        self.errors_label.setWordWrap(True)
        self.errors_label.setStyleSheet(u"color: #c62828;")

        self.verticalLayoutErrors.addWidget(self.errors_label)


        self.verticalLayoutLeft.addWidget(self.errorsGroupBox)

        self.horizontalLayoutButtons = QHBoxLayout()
        self.horizontalLayoutButtons.setObjectName(u"horizontalLayoutButtons")
        self.compare_button = QPushButton(self.leftPanel)
        self.compare_button.setObjectName(u"compare_button")

        self.horizontalLayoutButtons.addWidget(self.compare_button)

        self.exit_button = QPushButton(self.leftPanel)
        self.exit_button.setObjectName(u"exit_button")

        self.horizontalLayoutButtons.addWidget(self.exit_button)


        self.verticalLayoutLeft.addLayout(self.horizontalLayoutButtons)


        self.horizontalLayoutMain.addWidget(self.leftPanel)

        self.verticalSeparator = QFrame(MainWindow)
        self.verticalSeparator.setObjectName(u"verticalSeparator")
        self.verticalSeparator.setFrameShape(QFrame.VLine)
        self.verticalSeparator.setFrameShadow(QFrame.Plain)
        self.verticalSeparator.setStyleSheet(u"color: #c8c8c8;")

        self.horizontalLayoutMain.addWidget(self.verticalSeparator)

        self.rightPanel = QWidget(MainWindow)
        self.rightPanel.setObjectName(u"rightPanel")
        self.verticalLayoutRight = QVBoxLayout(self.rightPanel)
        self.verticalLayoutRight.setSpacing(12)
        self.verticalLayoutRight.setObjectName(u"verticalLayoutRight")
        self.verticalLayoutRight.setContentsMargins(20, 18, 20, 18)
        self.resultsLabel = QLabel(self.rightPanel)
        self.resultsLabel.setObjectName(u"resultsLabel")
        self.resultsLabel.setAlignment(Qt.AlignCenter)
        self.resultsLabel.setStyleSheet(u"font-size: 16px; font-weight: 600; padding: 4px 0 4px 0;")

        self.verticalLayoutRight.addWidget(self.resultsLabel)

        self.graph_view = QGraphicsView(self.rightPanel)
        self.graph_view.setObjectName(u"graph_view")
        self.graph_view.setMinimumSize(QSize(0, 290))

        self.verticalLayoutRight.addWidget(self.graph_view)

        self.results_table = QTableWidget(self.rightPanel)
        if (self.results_table.columnCount() < 11):
            self.results_table.setColumnCount(11)
        __qtablewidgetitem = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(7, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(8, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(9, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(10, __qtablewidgetitem10)
        if (self.results_table.rowCount() < 3):
            self.results_table.setRowCount(3)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.results_table.setItem(0, 0, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.results_table.setItem(1, 0, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.results_table.setItem(2, 0, __qtablewidgetitem13)
        self.results_table.setObjectName(u"results_table")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.results_table.sizePolicy().hasHeightForWidth())
        self.results_table.setSizePolicy(sizePolicy1)
        self.results_table.setMaximumSize(QSize(16777215, 260))
        self.results_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.results_table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.results_table.setShowGrid(True)
        self.results_table.horizontalHeader().setDefaultSectionSize(60)
        self.results_table.horizontalHeader().setStretchLastSection(False)
        self.results_table.verticalHeader().setVisible(False)

        self.verticalLayoutRight.addWidget(self.results_table)


        self.horizontalLayoutMain.addWidget(self.rightPanel)


        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0427\u0430\u043c\u043a\u0438\u043d \u0410\u043d\u0442\u043e\u043d; 25\u0412\u041f3;", None))
        self.titleControlLabel.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0430\u043d\u0435\u043b\u044c \u0443\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u0438\u044f", None))
        self.labelArraySize.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0430\u0437\u043c\u0435\u0440\u043d\u043e\u0441\u0442\u044c \u043c\u0430\u0441\u0441\u0438\u0432\u0430", None))
        self.labelArrayType.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0438\u043f \u0441\u043e\u0440\u0442\u0438\u0440\u0443\u0435\u043c\u043e\u0433\u043e \u043c\u0430\u0441\u0441\u0438\u0432\u0430", None))
        self.unsorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0435\u0443\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u043c\u0430\u0441\u0441\u0438\u0432", None))
        self.sorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u0423\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u043c\u0430\u0441\u0441\u0438\u0432", None))
        self.reverse_sorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u0423\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u0432 \u043e\u0431\u0440\u0430\u0442\u043d\u043e\u043c \u043f\u043e\u0440\u044f\u0434\u043a\u0435 \u043c\u0430\u0441\u0441\u0438\u0432", None))
        self.particaly_sorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u0427\u0430\u0441\u0442\u0438\u0447\u043d\u043e \u0443\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u043c\u0430\u0441\u0441\u0438\u0432", None))
        self.labelPartialPercent.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u043e\u0446\u0435\u043d\u0442 \u0443\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u043e\u0441\u0442\u0438", None))
        self.errorsGroupBox.setTitle(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u043b\u0435 \u0434\u043b\u044f \u0432\u044b\u0432\u043e\u0434\u0430 \u043e\u0448\u0438\u0431\u043e\u043a", None))
        self.errors_label.setText("")
        self.compare_button.setText(QCoreApplication.translate("MainWindow", u"\u2191\u2193  \u0421\u043e\u0440\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c", None))
        self.exit_button.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0445\u043e\u0434", None))
        self.resultsLabel.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442\u044b \u0440\u0430\u0431\u043e\u0442\u044b \u043f\u0440\u043e\u0433\u0440\u0430\u043c\u043c\u044b", None))
        ___qtablewidgetitem = self.results_table.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0438\u043f \u0441\u043e\u0440\u0442\u0438\u0440\u043e\u0432\u043a\u0438", None))
        ___qtablewidgetitem1 = self.results_table.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"10%", None))
        ___qtablewidgetitem2 = self.results_table.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"20%", None))
        ___qtablewidgetitem3 = self.results_table.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"30%", None))
        ___qtablewidgetitem4 = self.results_table.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"40%", None))
        ___qtablewidgetitem5 = self.results_table.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"50%", None))
        ___qtablewidgetitem6 = self.results_table.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"60%", None))
        ___qtablewidgetitem7 = self.results_table.horizontalHeaderItem(7)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"70%", None))
        ___qtablewidgetitem8 = self.results_table.horizontalHeaderItem(8)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"80%", None))
        ___qtablewidgetitem9 = self.results_table.horizontalHeaderItem(9)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"90%", None))
        ___qtablewidgetitem10 = self.results_table.horizontalHeaderItem(10)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"100%", None))

        __sortingEnabled = self.results_table.isSortingEnabled()
        self.results_table.setSortingEnabled(False)
        ___qtablewidgetitem11 = self.results_table.item(0, 0)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"\u0428\u0430\u0433 \u0412\u0438\u0440\u0442\u0430", None))
        ___qtablewidgetitem12 = self.results_table.item(1, 0)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"\u0428\u0430\u0433 \u041a\u043d\u0443\u0442\u0442\u0430", None))
        ___qtablewidgetitem13 = self.results_table.item(2, 0)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0435\u043b\u0435\u043d\u0438\u0435 \u043f\u043e\u043f\u043e\u043b\u0430\u043c", None))
        self.results_table.setSortingEnabled(__sortingEnabled)

    # retranslateUi

