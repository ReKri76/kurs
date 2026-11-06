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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QButtonGroup, QGraphicsView,
    QHBoxLayout, QHeaderView, QLabel, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1013, 520)
        MainWindow.setStyleSheet(u"QWidget {\n"
"    background: #ffffff;\n"
"    color: #202124;\n"
"    font-family: Arial, sans-serif;\n"
"    font-size: 13px;\n"
"}\n"
"QLabel { color: #3c4043; }\n"
"QSpinBox {\n"
"    background: #f8f9fa;\n"
"    border: 1px solid #bdc1c6;\n"
"    border-radius: 4px;\n"
"    padding: 5px 7px;\n"
"    min-width: 96px;\n"
"}\n"
"QSpinBox:focus { border: 1px solid #1a73e8; }\n"
"QSpinBox::up-button, QSpinBox::down-button {\n"
"    background: #5f6368;\n"
"    border-left: 1px solid #3c4043;\n"
"    width: 20px;\n"
"}\n"
"QSpinBox::up-button {\n"
"    border-bottom: 1px solid #ffffff;\n"
"}\n"
"QSpinBox::up-button:hover, QSpinBox::down-button:hover { background: #3c4043; }\n"
"\n"
"QPushButton {\n"
"    background: #f1f3f4;\n"
"    color: #202124;\n"
"    border: 1px solid #bdc1c6;\n"
"    border-radius: 4px;\n"
"    padding: 7px 11px;\n"
"}\n"
"QPushButton:hover { background: #e8eaed; border-color: #9aa0a6; }\n"
"QPushButton:checked {\n"
"    background: #e8f0fe;\n"
"    color: #1967d2;\n"
"    border-color: "
                        "#8ab4f8;\n"
"    font-weight: 600;\n"
"}\n"
"QPushButton#compare_button {\n"
"    background: #1a73e8;\n"
"    color: #ffffff;\n"
"    border-color: #1a73e8;\n"
"    font-weight: 600;\n"
"    padding: 8px 16px;\n"
"}\n"
"QPushButton#compare_button:hover { background: #1765cc; border-color: #1765cc; }\n"
"QGraphicsView {\n"
"    background: #ffffff;\n"
"    border: 1px solid #dadce0;\n"
"    border-radius: 4px;\n"
"}\n"
"QTableWidget {\n"
"    background: #ffffff;\n"
"    border: 1px solid #d0d5dd;\n"
"    border-radius: 3px;\n"
"    alternate-background-color: #fafbfc;\n"
"    color: #202124;\n"
"}\n"
"QHeaderView::section {\n"
"    background: #f3f6fa;\n"
"    color: #344054;\n"
"    border: none;\n"
"    border-bottom: 1px solid #d0d5dd;\n"
"    padding: 8px 10px;\n"
"    font-weight: 600;\n"
"}\n"
"QTableWidget::item {\n"
"    padding: 6px 10px;\n"
"    border-bottom: 1px solid #eaecf0;\n"
"}")
        self.verticalLayoutMain = QVBoxLayout(MainWindow)
        self.verticalLayoutMain.setObjectName(u"verticalLayoutMain")
        self.horizontalLayoutParams = QHBoxLayout()
        self.horizontalLayoutParams.setObjectName(u"horizontalLayoutParams")
        self.labelArraySize = QLabel(MainWindow)
        self.labelArraySize.setObjectName(u"labelArraySize")

        self.horizontalLayoutParams.addWidget(self.labelArraySize)

        self.spinArraySize = QSpinBox(MainWindow)
        self.spinArraySize.setObjectName(u"spinArraySize")
        self.spinArraySize.setMinimum(1)
        self.spinArraySize.setMaximum(2147483647)
        self.spinArraySize.setValue(1000)

        self.horizontalLayoutParams.addWidget(self.spinArraySize)

        self.horizontalSpacerParams = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayoutParams.addItem(self.horizontalSpacerParams)


        self.verticalLayoutMain.addLayout(self.horizontalLayoutParams)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.sorted_array_button = QPushButton(MainWindow)
        self.selectionGroup = QButtonGroup(MainWindow)
        self.selectionGroup.setObjectName(u"selectionGroup")
        self.selectionGroup.setExclusive(True)
        self.selectionGroup.addButton(self.sorted_array_button)
        self.sorted_array_button.setObjectName(u"sorted_array_button")
        self.sorted_array_button.setCheckable(True)

        self.horizontalLayout.addWidget(self.sorted_array_button)

        self.unsorted_array_button = QPushButton(MainWindow)
        self.selectionGroup.addButton(self.unsorted_array_button)
        self.unsorted_array_button.setObjectName(u"unsorted_array_button")
        self.unsorted_array_button.setCheckable(True)

        self.horizontalLayout.addWidget(self.unsorted_array_button)

        self.verticalLayoutPartialSort = QVBoxLayout()
        self.verticalLayoutPartialSort.setObjectName(u"verticalLayoutPartialSort")
        self.horizontalLayoutPartialPercent = QHBoxLayout()
        self.horizontalLayoutPartialPercent.setObjectName(u"horizontalLayoutPartialPercent")
        self.labelPartialPercent = QLabel(MainWindow)
        self.labelPartialPercent.setObjectName(u"labelPartialPercent")

        self.horizontalLayoutPartialPercent.addWidget(self.labelPartialPercent)

        self.spinPartialPercent = QSpinBox(MainWindow)
        self.spinPartialPercent.setObjectName(u"spinPartialPercent")
        self.spinPartialPercent.setMinimum(0)
        self.spinPartialPercent.setMaximum(100)

        self.horizontalLayoutPartialPercent.addWidget(self.spinPartialPercent)


        self.verticalLayoutPartialSort.addLayout(self.horizontalLayoutPartialPercent)

        self.particaly_sorted_array_button = QPushButton(MainWindow)
        self.selectionGroup.addButton(self.particaly_sorted_array_button)
        self.particaly_sorted_array_button.setObjectName(u"particaly_sorted_array_button")
        self.particaly_sorted_array_button.setCheckable(True)

        self.verticalLayoutPartialSort.addWidget(self.particaly_sorted_array_button)


        self.horizontalLayout.addLayout(self.verticalLayoutPartialSort)

        self.reverse_sorted_array_button = QPushButton(MainWindow)
        self.selectionGroup.addButton(self.reverse_sorted_array_button)
        self.reverse_sorted_array_button.setObjectName(u"reverse_sorted_array_button")
        self.reverse_sorted_array_button.setCheckable(True)

        self.horizontalLayout.addWidget(self.reverse_sorted_array_button)


        self.verticalLayoutMain.addLayout(self.horizontalLayout)

        self.graph_view = QGraphicsView(MainWindow)
        self.graph_view.setObjectName(u"graph_view")
        self.graph_view.setMinimumSize(QSize(0, 230))

        self.verticalLayoutMain.addWidget(self.graph_view)

        self.resultsLabel = QLabel(MainWindow)
        self.resultsLabel.setObjectName(u"resultsLabel")
        self.resultsLabel.setStyleSheet(u"font-size: 14px; font-weight: 600; color: #202124; margin-top: 4px;")

        self.verticalLayoutMain.addWidget(self.resultsLabel)

        self.results_table = QTableWidget(MainWindow)
        if (self.results_table.columnCount() < 4):
            self.results_table.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.results_table.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.results_table.setObjectName(u"results_table")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.results_table.sizePolicy().hasHeightForWidth())
        self.results_table.setSizePolicy(sizePolicy)
        self.results_table.setMinimumSize(QSize(0, 0))
        self.results_table.setMaximumSize(QSize(16777215, 158))
        self.results_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.results_table.setSelectionMode(QAbstractItemView.NoSelection)
        self.results_table.setAlternatingRowColors(True)
        self.results_table.setShowGrid(False)
        self.results_table.setColumnCount(4)

        self.verticalLayoutMain.addWidget(self.results_table)

        self.horizontalLayoutCompare = QHBoxLayout()
        self.horizontalLayoutCompare.setObjectName(u"horizontalLayoutCompare")
        self.compare_button = QPushButton(MainWindow)
        self.compare_button.setObjectName(u"compare_button")

        self.horizontalLayoutCompare.addWidget(self.compare_button)

        self.horizontalSpacerCompare = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayoutCompare.addItem(self.horizontalSpacerCompare)


        self.verticalLayoutMain.addLayout(self.horizontalLayoutCompare)


        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0427\u0430\u043c\u043a\u0438\u043d \u0410\u043d\u0442\u043e\u043d; 25\u0412\u041f3;", None))
        self.labelArraySize.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0430\u0437\u043c\u0435\u0440 \u0441\u043f\u0438\u0441\u043a\u0430:", None))
        self.sorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u0423\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a", None))
        self.unsorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0435 \u0443\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a", None))
        self.labelPartialPercent.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u043e\u0446\u0435\u043d\u0442:", None))
        self.spinPartialPercent.setSuffix(QCoreApplication.translate("MainWindow", u"%", None))
        self.particaly_sorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u0427\u0430\u0441\u0442\u0438\u0447\u043d\u043e \u0443\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a", None))
        self.reverse_sorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0431\u0440\u0430\u0442\u043d\u043e \u0443\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a", None))
        self.resultsLabel.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442\u044b \u0441\u0440\u0430\u0432\u043d\u0435\u043d\u0438\u044f", None))
        ___qtablewidgetitem = self.results_table.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"\u0410\u043b\u0433\u043e\u0440\u0438\u0442\u043c \u0441\u043e\u0440\u0442\u0438\u0440\u043e\u0432\u043a\u0438", None))
        ___qtablewidgetitem1 = self.results_table.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0438\u043f \u043f\u043e\u0441\u043b\u0435\u0434\u043e\u0432\u0430\u0442\u0435\u043b\u044c\u043d\u043e\u0441\u0442\u0438", None))
        ___qtablewidgetitem2 = self.results_table.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0430\u0437\u043c\u0435\u0440 \u0441\u043f\u0438\u0441\u043a\u0430", None))
        ___qtablewidgetitem3 = self.results_table.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"\u0412\u0440\u0435\u043c\u044f (\u0441\u0435\u043a.)", None))
        self.compare_button.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0440\u0430\u0432\u043d\u0438\u0442\u044c \u0438 \u043f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442", None))
    # retranslateUi

