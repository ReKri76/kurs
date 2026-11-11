from PySide6.QtWidgets import QHeaderView, QLabel, QTableWidgetItem, QWidget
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
        self.__clear_errors()

        chosen_button = self.ui.selectionGroup.checkedButton()
        if chosen_button is None:
            self.__write_error_message("Выберите тип последовательности перед сравнением.")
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
        if button_name not in arrays:
            self.__write_error_message(f"Неизвестный тип последовательности: {button_name}.")
            return

        if arrays[button_name][0].source is None:
            fun = arrays[button_name][1]
            try:
                if fun == create_partially_sorted_array:
                    arrays[button_name][0].source = self.__create_list_of_linked_lists(fun, size, self.__percent)
                else:
                    arrays[button_name][0].source = self.__create_list_of_linked_lists(fun, size)
            except MemoryError:
                self.__write_error_message("Недостаточно памяти для создания последовательности. Уменьшите размер массива.")
                return
            except Exception as e:
                self.__write_error_message(f"Не удалось создать последовательность: {e}")
                return
        arrays_to_sort = arrays[button_name][0].source
        comparisons = []
        methods = [wirt_sort, knutt_sort, double_sort]
        for method in methods:
            elapsed = []
            try:
                for i in range(len(arrays_to_sort)):
                    elapsed.append({f'{(i + 1) * 10}%': method(arrays_to_sort[i].copy())})
            except MemoryError:
                self.__write_error_message(f"Недостаточно памяти при выполнении: {self.__names[method]}.")
                return
            except Exception as e:
                self.__write_error_message(f"Ошибка при выполнении «{self.__names[method]}»: {e}")
                return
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
        table.clearContents()
        table.setRowCount(len(self.__comparisons))
        table.setColumnCount(11)
        for row, result in enumerate(self.__comparisons):
            table.setItem(row, 0, QTableWidgetItem(result["algorithm"]))
            for column, measurement in enumerate(result["elapsed"], start=1):
                elapsed = next(iter(measurement.values()))
                table.setItem(row, column, QTableWidgetItem(f"{elapsed:.6g}"))
        table.resizeRowsToContents()

    def eventFilter(self, watched, event):
        if watched is self.ui.graph_view.viewport()and event.type() == QEvent.Type.Resize and self.__comparisons is not None:
            self.__redraw_timer.start()
        return super().eventFilter(watched, event)

    def _draw_graph(self):
        if self.__comparisons is None:
            self.__write_error_message("Нет данных для построения графика. Сначала выполните сравнение.")
            return

        comparisons = self.__comparisons
        scene = self.__scene
        scene.clear()
        view = self.ui.graph_view
        width = max(view.viewport().width(), 1)
        height = max(view.viewport().height(), 1)
        scene.setSceneRect(0, 0, width, height)
        scene.setBackgroundBrush(QBrush(QColor("#ffffff")))

        title = scene.addText("Зависимость времени сортировки от размера массива")
        title.setDefaultTextColor(QColor("#253247"))
        title.setPos(16, 8)

        left_margin = 64
        right_margin = 24
        top_margin = 40
        bottom_margin = 46
        plot_left = left_margin
        plot_top = top_margin
        plot_width = max(width - left_margin - right_margin, 1)
        plot_height = max(height - top_margin - bottom_margin, 1)
        max_time = max(
            (next(iter(measurement.values())) for result in comparisons for measurement in result["elapsed"]),
            default=0,
        )
        max_time = max(max_time, 1e-12)
        grid_pen = QPen(QColor("#e5eaf0"))
        axis_pen = QPen(QColor("#64748b"), 1.5)

        scene.addLine(plot_left, plot_top, plot_left, plot_top + plot_height, axis_pen)
        scene.addLine(plot_left, plot_top + plot_height, plot_left + plot_width, plot_top + plot_height, axis_pen)
        for tick in range(11):
            x = plot_left + plot_width * tick / 10
            scene.addLine(x, plot_top, x, plot_top + plot_height, grid_pen)
            label = scene.addText(f"{tick * 10}%")
            label.setDefaultTextColor(QColor("#64748b"))
            label.setPos(x - label.boundingRect().width() / 2, plot_top + plot_height + 5)
        for tick in range(6):
            y = plot_top + plot_height * (1 - tick / 5)
            scene.addLine(plot_left, y, plot_left + plot_width, y, grid_pen)
            label = scene.addText(f"{max_time * tick / 5:.3g}")
            label.setDefaultTextColor(QColor("#64748b"))
            label.setPos(plot_left - label.boundingRect().width() - 6, y - label.boundingRect().height() / 2)

        colors = (QColor("#1a73e8"), QColor("#d93025"), QColor("#188038"))
        for index, result in enumerate(comparisons):
            color = colors[index % len(colors)]
            pen = QPen(color, 2.5)
            previous_x = previous_y = None
            for point_index, measurement in enumerate(result["elapsed"], start=1):
                elapsed = next(iter(measurement.values()))
                x = plot_left + plot_width * point_index / 10
                y = plot_top + plot_height * (1 - elapsed / max_time)
                if previous_x is not None:
                    scene.addLine(previous_x, previous_y, x, y, pen)
                scene.addEllipse(x - 3, y - 3, 6, 6, pen, QBrush(color))
                previous_x, previous_y = x, y
            legend = scene.addText(result["algorithm"])
            legend.setDefaultTextColor(color)
            legend.setPos(plot_left + 8, plot_top + 5 + index * 18)

        x_label = scene.addText("Размер массива, % от заданного")
        x_label.setDefaultTextColor(QColor("#334155"))
        x_label.setPos(plot_left + (plot_width - x_label.boundingRect().width()) / 2, height - 20)
        y_label = scene.addText("Время, сек.")
        y_label.setDefaultTextColor(QColor("#334155"))
        y_label.setPos(6, plot_top - 3)

        view.setScene(scene)

    def __create_list_of_linked_lists(self, function_to_create_one_linked_list, size, *params) -> list[LinkedList]:
        results = []
        for i in range(1,11):
            results.append(function_to_create_one_linked_list(size //10 * i, *params))
        return results

    def __clear_errors(self):
        layout = self.ui.errorsGroupBox.layout()
        for i in reversed(range(layout.count())):
            widget = layout.itemAt(i).widget()
            if widget is not None and widget is not self.ui.errors_label:
                layout.takeAt(i)
                widget.deleteLater()

    def __write_error_message(self, message: str):
        error_label = QLabel(message)
        error_label.setStyleSheet("color: red;")
        error_label.setWordWrap(True)
        self.ui.errorsGroupBox.layout().addWidget(error_label)

class Link:
    def __init__(self, source : LinkedList | None = None):
        self.source = source