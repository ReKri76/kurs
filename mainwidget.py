from PySide6.QtWidgets import QWidget
from ui_window import Ui_MainWindow
from PySide6.QtWidgets import QGraphicsScene
from PySide6.QtGui import QBrush, QColor, QPen
from PySide6.QtCore import QEvent, QTimer

from Utils import *

class MainWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.__comparisons = None
        self.__scene = QGraphicsScene(self)
        self.ui.graph_view.setScene(self.__scene)
        self.ui.graph_view.viewport().installEventFilter(self)
        self.__redraw_timer = QTimer(self)
        self.__redraw_timer.setSingleShot(True)
        self.__redraw_timer.setInterval(30)
        self.__redraw_timer.timeout.connect(self._draw_graph)
        self.__sorted_array = None
        self.__reversed_array = None
        self.__unsorted_array = None
        self.__partially_sorted_array = None
        self.__size = self.ui.spinArraySize.value()
        self.ui.compare_button.clicked.connect(self.compare)
        self.ui.selectionGroup.setExclusive(True)
        for button in self.ui.selectionGroup.buttons():
            button.setCheckable(True)
        self.__names = {
            wirt_sort: "Сортировка Вирта",
            knutt_sort: "Сортировка Кнута",
            double_sort: "Двойная сортировка",

            "sorted_array_button": "Отсортированная последовательность",
            "unsorted_array_button": "Случайная последовательность",
            "particaly_sorted_array_button": "Частично отсортированная последовательность",
            "reverse_sorted_array_button": "Обратно отсортированная последовательность",
        }

    def compare(self):
        chosen_button = self.ui.selectionGroup.checkedButton()
        if chosen_button is None:
            return

        size = self.ui.spinArraySize.value()
        if size != self.__size:
            self.__sorted_array = None
            self.__reversed_array = None
            self.__unsorted_array = None
            self.__partially_sorted_array = None
            self.__size = size

        button_name = chosen_button.objectName()
        arrays = {
            "sorted_array_button" : self.__sorted_array if self.__sorted_array is not None else create_sorted_array(size),
            "unsorted_array_button" : self.__unsorted_array if self.__unsorted_array is not None else create_unsorted_array(size),
            "particaly_sorted_array_button" : self.__partially_sorted_array if self.__partially_sorted_array is not None else create_partially_sorted_array(size),
            "reverse_sorted_array_button" : self.__reversed_array if self.__reversed_array is not None else create_reverse_sorted_array(size),
        }
        array_to_sort = arrays[button_name]
        comparisons = []
        methods = [wirt_sort, knutt_sort, double_sort]
        for method in methods:
            elapsed = method(array_to_sort.copy())
            comparisons.append((f"{self.__names[method]} - {self.__names[button_name]}", elapsed))
        self.__comparisons = comparisons
        self._draw_graph()

    def eventFilter(self, watched, event):
        if watched is self.ui.graph_view.viewport()and event.type() == QEvent.Type.Resize and self.__comparisons is not None:
            self.__redraw_timer.start()
        return super().eventFilter(watched, event)

    def _draw_graph(self):
        if self.__comparisons is None:
            return

        comparisons = self.__comparisons
        scene = self.__scene
        scene.clear()
        view = self.ui.graph_view
        width = max(view.viewport().width(), 1)
        height = max(view.viewport().height(), 1)
        scene.setSceneRect(0, 0, width, height)
        scene.setBackgroundBrush(QBrush(QColor("#ffffff")))

        title = scene.addText("Время сортировки в секундах")
        title.setDefaultTextColor(QColor("#253247"))
        title.setPos(16, 8)

        left_margin = min(max(width * 0.34, 150), width * 0.55)
        right_margin = 72
        top_margin = 42
        bottom_margin = 28
        plot_left = left_margin
        plot_width = max(width - plot_left - right_margin, 1)
        plot_height = max(height - top_margin - bottom_margin, 1)
        max_time = max((elapsed for _, elapsed in comparisons), default=0)
        max_time = max(max_time, 1e-12)
        row_height = plot_height / max(len(comparisons), 1)
        for tick in range(5):
            x = plot_left + plot_width * tick / 4
            scene.addLine(x, top_margin, x, top_margin + plot_height, QPen(QColor("#e5eaf0")))
            tick_label = scene.addText(f"{max_time * tick / 4:.3g}")
            tick_label.setDefaultTextColor(QColor("#64748b"))
            tick_label.setPos(x - tick_label.boundingRect().width() / 2, top_margin + plot_height + 4)

        for index, (label, elapsed) in enumerate(comparisons):
            y = top_margin + index * row_height
            category_label = scene.addText(label)
            category_label.setDefaultTextColor(QColor("#334155"))
            category_label.setPos(12, y + max((row_height - category_label.boundingRect().height()) / 2, 0))

            bar_height = min(24, row_height * 0.58)
            bar_width = max(elapsed / max_time * plot_width, 1)
            bar_y = y + (row_height - bar_height) / 2
            bar = scene.addRect(plot_left, bar_y, bar_width, bar_height)
            bar.setPen(QPen(QColor("#2563eb")))
            bar.setBrush(QBrush(QColor("#3b82f6")))

            time_label = scene.addText(f"{elapsed:.3g}")
            time_label.setDefaultTextColor(QColor("#253247"))
            time_label.setPos(min(plot_left + bar_width + 6, width - right_margin + 4),
                              bar_y + (bar_height - time_label.boundingRect().height()) / 2)

        view.setScene(scene)

