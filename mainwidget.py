from PySide6.QtWidgets import QWidget
from ui_window import Ui_MainWindow

from Utils import *

class MainWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.__sorted_array = None
        self.__reversed_array = None
        self.__unsorted_array = None
        self.__partially_sorted_array = None
        self.__max_value = self.ui.spinMaxElement.value()
        self.__size = self.ui.spinArraySize.value()
        self.ui.compare_button.clicked.connect(self.compare)
        self.ui.selectionGroup.setExclusive(True)
        for button in self.ui.selectionGroup.buttons():
            button.setCheckable(True)

    def compare(self):
        chosen_button = self.ui.selectionGroup.checkedButton()
        if chosen_button is None:
            return

        size = self.ui.spinArraySize.value()
        max_value = self.ui.spinMaxElement.value()
        if size != self.__size or max_value != self.__max_value:
            self.__sorted_array = None
            self.__reversed_array = None
            self.__unsorted_array = None
            self.__partially_sorted_array = None
            self.__size = size
            self.__max_value = max_value

        arrays = [
            ("sorted_array_button", "_MainWidget__sorted_array", create_sorted_array),
            ("unsorted_array_button", "_MainWidget__unsorted_array", create_unsorted_array),
            ("particaly_sorted_array_button", "_MainWidget__partially_sorted_array", create_partially_sorted_array),
            ("reverse_sorted_array_button", "_MainWidget__reversed_array", create_reverse_sorted_array),
        ]
        sort_methods = [
            ("knutt_button", knutt_sort),
            ("wirt_button", wirt_sort),
            ("double_button", double_sort),
        ]

        button_name = chosen_button.objectName()
        comparisons = []
        if button_name in {name for name, _ in sort_methods}:
            selected_methods = [method for name, method in sort_methods if name == button_name]
            selected_arrays = arrays
        else:
            selected_methods = [method for _, method in sort_methods]
            selected_arrays = [array for array in arrays if array[0] == button_name]
            if not selected_arrays:
                return

        for array_button, attribute, create_array in selected_arrays:
            array = getattr(self, attribute)
            if array is None:
                if array_button == "particaly_sorted_array_button" and size < 4:
                    array = create_sorted_array(size, max_value)
                else:
                    array = create_array(size, max_value)
                while array.size < size:
                    array.append(array.tail.value + max_value / size)
                setattr(self, attribute, array)

            array_label = {
                "sorted_array_button": "Отсортировнная полседовательность",
                "unsorted_array_button": "Не отсортированная последовательность",
                "particaly_sorted_array_button": "Частично отстортированная полседовательность",
                "reverse_sorted_array_button": "Обратно отсортировнная полседовательность",
            }[array_button]
            method_label = {
                "knutt_sort": "Шаг Кнутта",
                "wirt_sort": "Шаг Вирта",
                "double_sort": "Деление пополам",
            }
            for method in selected_methods:
                elapsed = method(LinkedList(array.to_array()))
                comparisons.append((f"{method_label[method.__name__]} - {array_label}", elapsed))

        from PySide6.QtWidgets import QGraphicsScene
        from PySide6.QtGui import QBrush, QColor, QPen

        scene = QGraphicsScene(self)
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
            time_label.setPos(min(plot_left + bar_width + 6, width - right_margin + 4), bar_y + (bar_height - time_label.boundingRect().height()) / 2)

        view.setScene(scene)
        view.fitInView(scene.sceneRect())
