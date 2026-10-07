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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QPlainTextEdit,
    QPushButton, QSizePolicy, QSpacerItem, QSpinBox,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 520)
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

        self.horizontalLayoutMethods = QHBoxLayout()
        self.horizontalLayoutMethods.setSpacing(0)
        self.horizontalLayoutMethods.setObjectName(u"horizontalLayoutMethods")
        self.btnDivision = QPushButton(MainWindow)
        self.btnDivision.setObjectName(u"btnDivision")
        self.btnDivision.setCheckable(True)
        self.btnDivision.setAutoExclusive(True)

        self.horizontalLayoutMethods.addWidget(self.btnDivision)

        self.btnMidSquare = QPushButton(MainWindow)
        self.btnMidSquare.setObjectName(u"btnMidSquare")
        self.btnMidSquare.setCheckable(True)
        self.btnMidSquare.setAutoExclusive(True)

        self.horizontalLayoutMethods.addWidget(self.btnMidSquare)

        self.btnFolding = QPushButton(MainWindow)
        self.btnFolding.setObjectName(u"btnFolding")
        self.btnFolding.setCheckable(True)
        self.btnFolding.setAutoExclusive(True)

        self.horizontalLayoutMethods.addWidget(self.btnFolding)

        self.btnMultiplication = QPushButton(MainWindow)
        self.btnMultiplication.setObjectName(u"btnMultiplication")
        self.btnMultiplication.setCheckable(True)
        self.btnMultiplication.setAutoExclusive(True)

        self.horizontalLayoutMethods.addWidget(self.btnMultiplication)

        self.btnRadixConversion = QPushButton(MainWindow)
        self.btnRadixConversion.setObjectName(u"btnRadixConversion")
        self.btnRadixConversion.setCheckable(True)
        self.btnRadixConversion.setAutoExclusive(True)

        self.horizontalLayoutMethods.addWidget(self.btnRadixConversion)

        self.btnAllMethods = QPushButton(MainWindow)
        self.btnAllMethods.setObjectName(u"btnAllMethods")
        self.btnAllMethods.setCheckable(True)
        self.btnAllMethods.setChecked(True)
        self.btnAllMethods.setAutoExclusive(True)

        self.horizontalLayoutMethods.addWidget(self.btnAllMethods)

        self.horizontalSpacerMethods = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayoutMethods.addItem(self.horizontalSpacerMethods)


        self.verticalLayoutMain.addLayout(self.horizontalLayoutMethods)

        self.textOutput = QPlainTextEdit(MainWindow)
        self.textOutput.setObjectName(u"textOutput")
        self.textOutput.setReadOnly(True)

        self.verticalLayoutMain.addWidget(self.textOutput)

        self.textResult = QPlainTextEdit(MainWindow)
        self.textResult.setObjectName(u"textResult")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.textResult.sizePolicy().hasHeightForWidth())
        self.textResult.setSizePolicy(sizePolicy)
        self.textResult.setMinimumSize(QSize(0, 60))
        self.textResult.setMaximumSize(QSize(16777215, 60))
        self.textResult.setReadOnly(True)

        self.verticalLayoutMain.addWidget(self.textResult)

        self.horizontalLayoutCompare = QHBoxLayout()
        self.horizontalLayoutCompare.setObjectName(u"horizontalLayoutCompare")
        self.btnCompare = QPushButton(MainWindow)
        self.btnCompare.setObjectName(u"btnCompare")

        self.horizontalLayoutCompare.addWidget(self.btnCompare)

        self.horizontalSpacerCompare = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayoutCompare.addItem(self.horizontalSpacerCompare)


        self.verticalLayoutMain.addLayout(self.horizontalLayoutCompare)


        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0442\u043e\u0434\u044b \u0445\u0435\u0448\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u044f", None))
        self.labelArraySize.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0430\u0437\u043c\u0435\u0440 \u043c\u0430\u0441\u0441\u0438\u0432\u0430:", None))
        self.labelMaxElement.setText(QCoreApplication.translate("MainWindow", u"\u0420\u0430\u0437\u043c\u0435\u0440 \u043c\u0430\u043a\u0441\u0438\u043c\u0430\u043b\u044c\u043d\u043e\u0433\u043e \u044d\u043b\u0435\u043c\u0435\u043d\u0442\u0430 \u043c\u0430\u0441\u0441\u0438\u0432\u0430:", None))
        self.btnDivision.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0442\u043e\u0434 \u0434\u0435\u043b\u0435\u043d\u0438\u044f", None))
        self.btnMidSquare.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0442\u043e\u0434 \u0441\u0435\u0440\u0435\u0434\u0438\u043d\u044b \u043a\u0432\u0430\u0434\u0440\u0430\u0442\u0430", None))
        self.btnFolding.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0442\u043e\u0434 \u0441\u0432\u0435\u0440\u0442\u044b\u0432\u0430\u043d\u0438\u044f", None))
        self.btnMultiplication.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0442\u043e\u0434 \u0443\u043c\u043d\u043e\u0436\u0435\u043d\u0438\u044f", None))
        self.btnRadixConversion.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0435\u0442\u043e\u0434 \u043f\u0440\u0435\u043e\u0431\u0440\u0430\u0437\u043e\u0432\u0430\u043d\u0438\u044f \u0441\u0438\u0441\u0442\u0435\u043c \u0441\u0447\u0438\u0441\u043b\u0435\u043d\u0438\u044f", None))
        self.btnAllMethods.setText(QCoreApplication.translate("MainWindow", u"\u0412\u0441\u0435 \u043c\u0435\u0442\u043e\u0434\u044b", None))
        self.btnCompare.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0440\u0430\u0432\u043d\u0438\u0442\u044c \u0438 \u043f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442", None))
    # retranslateUi

