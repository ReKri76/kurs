from PySide6.QtWidgets import QHeaderView, QTableWidgetItem, QWidget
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
        self.ui.results_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.__redraw_timer = QTimer(self)
        self.__redraw_timer.setSingleShot(True)
        self.__redraw_timer.setInterval(30)
        self.__redraw_timer.timeout.connect(self._draw_graph)
        self.__sorted_array = Link()
        self.__reversed_array = Link()
        self.__unsorted_array = Link()
        self.__partially_sorted_array = Link()
        self.__size = self.ui.spinArraySize.value()
        self.__percent = 50
        self.ui.spinPartialPercent.setValue(self.__percent)
        self.ui.labelPartialPercent.hide()
        self.ui.spinPartialPercent.hide()
        self.ui.compare_button.clicked.connect(self.compare)
        self.ui.selectionGroup.buttonClicked.connect(self._update_partial_percent_visibility)
        self.ui.spinPartialPercent.valueChanged.connect(self._set_percent)
        self.ui.selectionGroup.setExclusive(True)
        self.__percent = 50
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

    def _set_percent(self, percent):
        self.__percent = percent

    def _update_partial_percent_visibility(self, button):
        is_partially_sorted = button is self.ui.particaly_sorted_array_button
        self.ui.labelPartialPercent.setVisible(is_partially_sorted)
        self.ui.spinPartialPercent.setVisible(is_partially_sorted)

    def compare(self):
        chosen_button = self.ui.selectionGroup.checkedButton()
        if chosen_button is None:
            return

        size = self.ui.spinArraySize.value()
        if size != self.__size:
            self.__sorted_array = Link()
            self.__reversed_array = Link()
            self.__unsorted_array = Link()
            self.__partially_sorted_array = Link()
            self.__size = size
        if self.ui.spinPartialPercent.value() != self.__percent:
            self.__percent = self.ui.spinPartialPercent.value()
            self.__partially_sorted_array = Link()

        arrays = {
            "sorted_array_button" : [self.__sorted_array, create_sorted_array],
            "unsorted_array_button" : [self.__unsorted_array, create_unsorted_array],
            "particaly_sorted_array_button" : [self.__partially_sorted_array, create_partially_sorted_array],
            "reverse_sorted_array_button" : [self.__reversed_array, create_reverse_sorted_array],
        }

        button_name = chosen_button.objectName()
        if arrays[button_name][0].source is None:
            fun = arrays[button_name][1]
            if fun == create_partially_sorted_array:
                arrays[button_name][0].source = self.__create_list_of_linked_lists(fun, size, self.__percent)
            else:
                arrays[button_name][0].source = self.__create_list_of_linked_lists(fun, size)
        arrays_to_sort = arrays[button_name][0].source
        comparisons = []
        methods = [wirt_sort, knutt_sort, double_sort]
        for method in methods:
            elapsed = []
            for i in range(len(arrays_to_sort)):
                elapsed.append({f'{(i + 1) * 10}%': method(arrays_to_sort[i].copy())})
            comparisons.append({
                "algorithm": self.__names[method],
                "sequence": self.__names[button_name],
                "size": size,
                "elapsed": elapsed,
            })
        self.__comparisons = comparisons
        self._update_results_table()
        self._draw_graph()

    def _update_results_table(self):
        table = self.ui.results_table
        table.setRowCount(len(self.__comparisons))
        for row, result in enumerate(self.__comparisons):
            values = (
                result["algorithm"],
                result["sequence"],
                str(result["size"]),
                f"{result['elapsed']:.6g}",
            )
            for column, value in enumerate(values):
                table.setItem(row, column, QTableWidgetItem(value))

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
        max_time = max((result["elapsed"] for result in comparisons), default=0)
        max_time = max(max_time, 1e-12)
        row_height = plot_height / max(len(comparisons), 1)
        for tick in range(5):
            x = plot_left + plot_width * tick / 4
            scene.addLine(x, top_margin, x, top_margin + plot_height, QPen(QColor("#e5eaf0")))
            tick_label = scene.addText(f"{max_time * tick / 4:.3g}")
            tick_label.setDefaultTextColor(QColor("#64748b"))
            tick_label.setPos(x - tick_label.boundingRect().width() / 2, top_margin + plot_height + 4)

        for index, result in enumerate(comparisons):
            label = result["algorithm"]
            elapsed = result["elapsed"]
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

    def __create_list_of_linked_lists(self, function_to_create_one_linked_list, size, *params) -> list[LinkedList]:
        results = []
        for i in range(1,11):
            results.append(function_to_create_one_linked_list(size //10 * i, *params))
        return results

class Link:
    def __init__(self, source : LinkedList | None = None):
        self.source = source
