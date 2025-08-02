import sys

from PyQt5.QtWidgets import QApplication

from app.main_window.main_window import MainWindow
from app.floating_ball.floating_ball import FloatingBall


# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    app = QApplication(sys.argv)

    # 创建主窗口
    main_window = MainWindow()

    # 创建悬浮球，关联主窗口
    floating_ball = FloatingBall(main_window)
    floating_ball.show()  # 显示悬浮球

    sys.exit(app.exec_())



# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
