import os
import sys

from PySide6.QtCore import Qt, QPoint
from PySide6.QtGui import QIcon
from PySide6.QtGui import QMovie
from PySide6.QtWidgets import QApplication, QLabel, QMenu
from PySide6.QtWidgets import QSystemTrayIcon


class DesktopPet(QLabel):
    def __init__(self):
        super().__init__()

        # 窗口属性
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)

        # 初始状态
        self.mood = "happy"
        self.movie = QMovie(resource_path("assets/happy.gif"))
        self.setMovie(self.movie)
        self.movie.start()

        self.resize(200, 200)

        # 系统托盘
        self.tray = QSystemTrayIcon(
            QIcon(resource_path("assets/icon.ico")),
            self
        )
        self.tray.setToolTip("桌面宠物")

        tray_menu = QMenu()
        tray_menu.addAction("显示", self.show)
        tray_menu.addAction("隐藏", self.hide)
        tray_menu.addSeparator()
        tray_menu.addAction("退出", QApplication.quit)

        self.tray.setContextMenu(tray_menu)
        self.tray.show()

        # 拖动
        self.drag_pos = QPoint()

    def set_mood(self, mood):
        self.mood = mood
        self.movie.stop()
        self.movie = QMovie(resource_path(f"assets/{mood}.gif"))
        self.setMovie(self.movie)
        self.movie.start()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton:
            self.move(self.pos() + event.globalPosition().toPoint() - self.drag_pos)
            self.drag_pos = event.globalPosition().toPoint()

    def contextMenuEvent(self, event):
        menu = QMenu(self)
        menu.addAction("😊 开心", lambda: self.set_mood("happy"))
        menu.addAction("😢 难过", lambda: self.set_mood("sad"))
        menu.addAction("😠 生气", lambda: self.set_mood("angry"))
        menu.addAction("😐 发呆", lambda: self.set_mood("idle"))
        menu.addSeparator()
        menu.addAction("❌ 退出", QApplication.quit)
        menu.exec(event.globalPos())


def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(resource_path("assets/icon.ico")))
    pet = DesktopPet()
    pet.show()
    sys.exit(app.exec())
