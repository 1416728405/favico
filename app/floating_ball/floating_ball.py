# -*- coding: utf-8 -*-
# @Time    : 2025/8/3 01:15
# @File    : floating_ball.py


import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QMainWindow,
							 QVBoxLayout, QLabel, QPushButton, QMenu)
from PyQt5.QtCore import Qt, QPoint, QSize
from PyQt5.QtGui import QPainter, QBrush, QColor, QIcon, QPixmap, QPainterPath


class FloatingBall(QWidget):
	"""悬浮球组件"""


	def __init__(self, main_window, parent=None):
		super().__init__(parent)
		self.main_window = main_window
		self.initUI()

		# 记录鼠标位置，用于拖动
		self.dragging = False
		self.moving = False
		self.context_menu = None
		self.image_path = "./resources/favicon.png"
		self.load_image()
		self.offset = QPoint()

	def initUI(self):
		# 设置悬浮球为圆形，无边框
		self.setWindowFlags(
			Qt.FramelessWindowHint |  # 无边框
			Qt.WindowStaysOnTopHint |  # 置顶
			Qt.Tool  # 工具窗口，任务栏不显示
		)
		self.setAttribute(Qt.WA_TranslucentBackground)  # 背景透明
		self.setFixedSize(60, 60)  # 固定大小

		# 关联点击事件到主窗口显示/隐藏
		self.main_window.hide()  # 初始隐藏主窗口
		self.alpha = 30

	def load_image(self):
		"""加载图案图片"""
		self.pixmap = QPixmap(self.image_path)
		# 检查图片是否加载成功
		if self.pixmap.isNull():
			print(f"警告: 无法加载图片 {self.image_path}")
			# 创建一个默认图案作为备用
			self.pixmap = QPixmap(60, 60)
			self.pixmap.fill(QColor(50, 150, 255, 100))

	def paintEvent(self, event):
		"""绘制圆形悬浮球"""
		painter = QPainter(self)
		painter.setRenderHint(QPainter.Antialiasing)  # 抗锯齿
		brush = QBrush(QColor(0, 0, 0, self.alpha))  # 黑色
		painter.setBrush(brush)

		# 创建圆形路径（确保图案显示为圆形）
		path = QPainterPath()
		path.addEllipse(0, 0, self.width(), self.height())
		painter.setClipPath(path)  # 只在圆形区域内绘制


		# 绘制背景图案（缩放以适应圆形）
		scaled_pixmap = self.pixmap.scaled(
			self.size(),
			Qt.KeepAspectRatio,
			Qt.SmoothTransformation  # 平滑缩放
		)
		painter.setOpacity(1)
		painter.drawPixmap(0, 0, scaled_pixmap)

		# 绘制圆形

		painter.drawEllipse(0, 0, self.width(), self.height())

		# 可以添加图标或文字
		painter.setPen(QColor(255, 255, 255))  # 白色文字
		painter.drawText(self.rect(), Qt.AlignCenter, "")  # 菜单图标

	def mousePressEvent(self, event):
		"""鼠标按下事件，用于拖动"""
		if event.button() == Qt.LeftButton:
			self.dragging = True
			self.offset = event.pos()

	def mouseMoveEvent(self, event):
		"""鼠标移动事件，实现拖动"""
		if self.dragging:
			self.moving = True
			self.move(event.globalPos() - self.offset)

	def mouseReleaseEvent(self, event):
		"""鼠标释放事件，切换主窗口显示状态"""
		if event.button() != Qt.LeftButton:
			return
		is_moving = self.moving
		self.dragging = False
		self.moving = False
		# 单左键点击释放
		if not is_moving:
			if self.main_window.isVisible() and not self.main_window.windowState() & Qt.WindowMinimized:
				self.main_window.hide()
			else:
				self.main_window.showNormal()
				# 主窗口显示在悬浮球旁边
				ball_pos = self.pos()
				self.main_window.move(ball_pos.x() + 70, ball_pos.y())


	def contextMenuEvent(self, event):
		"""右键菜单事件"""
		# 创建菜单
		self.context_menu = QMenu(self)

		# 添加退出动作
		exit_action = self.context_menu.addAction("退出")
		exit_action.triggered.connect(QApplication.instance().quit)

		# 在鼠标位置显示菜单
		self.context_menu.exec_(event.globalPos())

