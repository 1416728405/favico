# -*- coding: utf-8 -*-
# @Time    : 2025/8/3 00:43
# @File    : main_window.py


import sys

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon, QPixmap, QColor
from PyQt5.QtWidgets import QWidget, QApplication, QVBoxLayout, QLabel, QPushButton, QMainWindow


class MainWindow(QMainWindow):

	def __init__(self):
		super().__init__()

		self.setWindowTitle("异形工厂")
		self.setGeometry(100, 100, 400, 300)  # 位置和大小

		# 设置主窗口为置顶
		self.setWindowFlags(Qt.WindowStaysOnTopHint)
		self.image_path = "./resources/favicon.png"
		self.setWindowIcon(QIcon(self.image_path))

		# 添加一些示例内容
		central_widget = QWidget()
		self.setCentralWidget(central_widget)

	def closeEvent(self, event):
		"""重写关闭事件，点击×时隐藏而不是退出"""
		event.ignore()  # 忽略默认的关闭行为
		self.hide()  # 改为隐藏窗口
