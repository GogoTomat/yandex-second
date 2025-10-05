# # import sys
# #
# # from PyQt6.QtCore import QSize, Qt
# # from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton
# #
# #
# # class MainWindow(QMainWindow):
# #     def __init__(self):
# #         super().__init__()
# #
# #         self.button_checked = True
# #         self.setWindowTitle("Oleg")
# #         button = QPushButton("Nikifor")
# #         button.setCheckable(True)
# #         button.clicked.connect(self.was_toggled)
# #         button.setChecked(self.button_checked)
# #
# #         self.setFixedSize(QSize(400, 300))
# #
# #         self.setCentralWidget(button)
# #
# #     def is_clicked(self):
# #         print("Clicked")
# #
# #     def was_toggled(self, checked):
# #         self.button_checked = checked
# #         print(self.button_checked)
# #
# #
# # app = QApplication(sys.argv)
# # window = MainWindow()
# # window.show()
# #
# # app.exec()
# #
# #
# # # class MainWindow(QMainWindow):
# # #     def __init__(self):
# # #         super(MainWindow).__init__()
# # #
# # #         self.setWindowTitle("App")
# # #
# # # app = QApplication(sys.argv)
# # # window = MainWindow()
# # # window.show()
# # #
# # # app.exec()
# #
# import sys
#
# from PyQt6.QtWidgets import QApplication, QWidget, QPushButton
#
#
# class Example(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.initUI()
#
#     def initUI(self):
#         self.setGeometry(300, 300, 300, 300)
#         self.setWindowTitle('Четвёртая программа')
#
#         self.btn = QPushButton('0', self)
#         self.btn.resize(100, 100)
#         self.btn.move(100, 100)
#         # Подпишем функцию-слот self.count() на сигнал clicked кнопки btn
#         self.btn.clicked.connect(self.count)
#
#     def count(self):
#         # Не забываем, что надпись на кнопке - это текст.
#         self.btn.setText(f"{int(self.btn.text()) + 1}")
#
#
# if __name__ == '__main__':
#     app = QApplication(sys.argv)
#     ex = Example()
#     ex.show()
#     sys.exit(app.exec())


import sys

from PyQt6.QtWidgets import QWidget, QLineEdit, QPushButton, QApplication


class WordTrick(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Фокус со словами")
        self.setGeometry(300, 300, 370, 50)

        self.first_value = QLineEdit(self)
        self.first_value.move(10, 10)
        self.first_value.resize(150, 30)

        self.trick_button = QPushButton('->', self)
        self.trick_button.move(165, 10)
        self.trick_button.resize(30, 30)
        self.trick_button.clicked.connect(self.make_trick)

        self.left_to_right = True

        self.second_value = QLineEdit(self)
        self.second_value.move(200, 10)
        self.second_value.resize(150, 30)

    def make_trick(self):
        if self.left_to_right:
            self.second_value.setText(self.first_value.text())
            self.left_to_right = False
            self.first_value.setText('')
            self.trick_button.setText('<-')
        else:
            self.first_value.setText(self.second_value.text())
            self.left_to_right = True
            self.second_value.setText('')
            self.trick_button.setText('->')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    wt = WordTrick()
    wt.show()
    sys.exit(app.exec())
