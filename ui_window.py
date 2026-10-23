# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QGraphicsView, QHBoxLayout,
    QLabel, QPushButton, QSizePolicy, QSpacerItem,
    QSpinBox, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1013, 520)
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
        self.spinArraySize.setValue(100000)

        self.horizontalLayoutParams.addWidget(self.spinArraySize)

        self.horizontalSpacerParams = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayoutParams.addItem(self.horizontalSpacerParams)

        self.labelMaxElement = QLabel(MainWindow)
        self.labelMaxElement.setObjectName(u"labelMaxElement")

        self.horizontalLayoutParams.addWidget(self.labelMaxElement)

        self.spinMaxElement = QSpinBox(MainWindow)
        self.spinMaxElement.setObjectName(u"spinMaxElement")
        self.spinMaxElement.setMinimum(1)
        self.spinMaxElement.setMaximum(2147483647)
        self.spinMaxElement.setValue(100000)

        self.horizontalLayoutParams.addWidget(self.spinMaxElement)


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

        self.particaly_sorted_array_button = QPushButton(MainWindow)
        self.selectionGroup.addButton(self.particaly_sorted_array_button)
        self.particaly_sorted_array_button.setObjectName(u"particaly_sorted_array_button")
        self.particaly_sorted_array_button.setCheckable(True)

        self.horizontalLayout.addWidget(self.particaly_sorted_array_button)

        self.reverse_sorted_array_button = QPushButton(MainWindow)
        self.selectionGroup.addButton(self.reverse_sorted_array_button)
        self.reverse_sorted_array_button.setObjectName(u"reverse_sorted_array_button")
        self.reverse_sorted_array_button.setCheckable(True)

        self.horizontalLayout.addWidget(self.reverse_sorted_array_button)


        self.verticalLayoutMain.addLayout(self.horizontalLayout)

        self.horizontalLayoutMethods = QHBoxLayout()
        self.horizontalLayoutMethods.setSpacing(0)
        self.horizontalLayoutMethods.setObjectName(u"horizontalLayoutMethods")
        self.knutt_button = QPushButton(MainWindow)
        self.selectionGroup.addButton(self.knutt_button)
        self.knutt_button.setObjectName(u"knutt_button")
        self.knutt_button.setCheckable(True)

        self.horizontalLayoutMethods.addWidget(self.knutt_button)

        self.wirt_button = QPushButton(MainWindow)
        self.selectionGroup.addButton(self.wirt_button)
        self.wirt_button.setObjectName(u"wirt_button")
        self.wirt_button.setCheckable(True)

        self.horizontalLayoutMethods.addWidget(self.wirt_button)

        self.double_button = QPushButton(MainWindow)
        self.selectionGroup.addButton(self.double_button)
        self.double_button.setObjectName(u"double_button")
        self.double_button.setCheckable(True)

        self.horizontalLayoutMethods.addWidget(self.double_button)


        self.verticalLayoutMain.addLayout(self.horizontalLayoutMethods)

        self.graph_view = QGraphicsView(MainWindow)
        self.graph_view.setObjectName(u"graph_view")

        self.verticalLayoutMain.addWidget(self.graph_view)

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
        self.labelMaxElement.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0430\u0437\u043c\u0435\u0440 \u043c\u0430\u043a\u0441\u0438\u043c\u0430\u043b\u044c\u043d\u043e\u0433\u043e \u044d\u043b\u0435\u043c\u0435\u043d\u0442\u0430 \u0441\u043f\u0438\u0441\u043a\u0430:", None))
        self.sorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u0423\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a", None))
        self.unsorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0435 \u0443\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a", None))
        self.particaly_sorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u0427\u0430\u0441\u0442\u0438\u0447\u043d\u043e \u0443\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a", None))
        self.reverse_sorted_array_button.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0431\u0440\u0430\u0442\u043d\u043e \u0443\u043f\u043e\u0440\u044f\u0434\u043e\u0447\u0435\u043d\u043d\u044b\u0439 \u0441\u043f\u0438\u0441\u043e\u043a", None))
        self.knutt_button.setText(QCoreApplication.translate("MainWindow", u"\u0410\u043b\u0433\u043e\u0440\u0438\u0442\u043c \u0412\u0438\u0440\u0442\u0430", None))
        self.wirt_button.setText(QCoreApplication.translate("MainWindow", u"\u0410\u043b\u0433\u043e\u0440\u0438\u0442\u043c \u041a\u043d\u0443\u0442\u0430", None))
        self.double_button.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0435\u043b\u0435\u043d\u0438\u0435 \u043f\u043e\u043f\u043e\u043b\u0430\u043c", None))
        self.compare_button.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0440\u0430\u0432\u043d\u0438\u0442\u044c \u0438 \u043f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442", None))
    # retranslateUi

