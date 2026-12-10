from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.connect_signals()
        self.update_counter()

    def init_ui(self):
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.title_label = QLabel("Новая задача")
        self.done_button = QPushButton("Удалить выполненные")
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название задачи")
        self.add_button = QPushButton("Добавить")
        self.task_list = QListWidget()
        self.delete_button = QPushButton("Удалить")
        self.clear_button = QPushButton("Очистить всё")
        self.counter_label = QLabel("Количество задач: 0")

        header_layout = QHBoxLayout()
        header_layout.addWidget(self.title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.done_button)

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.delete_button)
        buttons_layout.addWidget(self.clear_button)

        main_layout = QVBoxLayout()
        main_layout.addLayout(header_layout)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.counter_label)

        central_widget.setLayout(main_layout)

    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)
        self.task_input.returnPressed.connect(self.add_task)
        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button.clicked.connect(self.clear_tasks)
        self.done_button.clicked.connect(self.delete_done_tasks)
        self.task_list.itemChanged.connect(self.update_counter)

    def add_task(self):
        text = self.task_input.text().strip()

        if not text:
            QMessageBox.warning(self, "Ошибка", "Введите название задачи")
            return

        item = QListWidgetItem(text)
        item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
        item.setCheckState(Qt.CheckState.Unchecked)
        self.task_list.addItem(item)
        self.task_input.clear()
        self.update_counter()

    def delete_task(self):
        item = self.task_list.currentItem()

        if item is None:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для удаления")
            return

        answer = QMessageBox.question(
            self,
            "Удаление",
            "Удалить выбранную задачу?",
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        row = self.task_list.row(item)
        self.task_list.takeItem(row)
        self.update_counter()

    def clear_tasks(self):
        if self.task_list.count() == 0:
            QMessageBox.information(self, "Очистка", "Список задач уже пуст")
            return

        answer = QMessageBox.question(
            self,
            "Очистка",
            "Удалить все задачи?",
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        self.task_list.clear()
        self.update_counter()

    def delete_done_tasks(self):
        if self.done_count() == 0:
            QMessageBox.information(self, "Удаление", "Выполненных задач нет")
            return

        answer = QMessageBox.question(
            self,
            "Удаление",
            "Удалить выполненные задачи?",
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        for row in range(self.task_list.count() - 1, -1, -1):
            item = self.task_list.item(row)
            if item.checkState() == Qt.CheckState.Checked:
                self.task_list.takeItem(row)

        self.update_counter()

    def done_count(self):
        count = 0

        for row in range(self.task_list.count()):
            item = self.task_list.item(row)
            if item.checkState() == Qt.CheckState.Checked:
                count = count + 1

        return count

    def update_counter(self):
        count = self.task_list.count()
        done = self.done_count()

        self.counter_label.setText(f"Количество задач: {count}")
        self.setWindowTitle(f"Менеджер задач: {count}")
        self.statusBar().showMessage(f"Выполнено: {done} из {count}")
