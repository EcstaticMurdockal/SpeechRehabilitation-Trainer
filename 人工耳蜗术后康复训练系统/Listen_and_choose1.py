import sys
import random
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QPushButton, QHBoxLayout, QVBoxLayout, QMessageBox)
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import Qt, QUrl
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
TEST_DATA = [
    {
        "sound": "D:\QtDesginer声音与图片\汽车.mp3", # 声音文件路径
        "images": [  # 图片选项（第一个为正确答案）
            "D:\QtDesginer声音与图片\汽车.jpg",
            "D:\QtDesginer声音与图片\轮船.jpg",
            "D:\QtDesginer声音与图片\飞机.jpg",
           "D:\QtDesginer声音与图片\电瓶车.jpg",
        ]
    },
    {
        "sound": "D:\QtDesginer声音与图片\飞机.mp3",  # 声音文件路径
        "images": [  # 图片选项（第一个为正确答案）
            "D:\QtDesginer声音与图片\飞机.jpg",
            "D:\QtDesginer声音与图片\轮船.jpg",
            "D:\QtDesginer声音与图片\火车.jpg",
            "D:\QtDesginer声音与图片\电瓶车.jpg",
        ]
    },

]

class QuizApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_question = 0
        self.score = 0
        self.initUI()
        self.load_question()

    def initUI(self):
        """初始化界面组件"""
        self.setWindowTitle('声音图片配对测试')
        self.setGeometry(300, 300, 800, 600)

        # 创建媒体播放器
        self.mediaPlayer = QMediaPlayer()

        # 主控件
        main_widget = QWidget()
        self.setCentralWidget(main_widget)

        # 布局设置
        vbox = QVBoxLayout()

        # 标题
        self.title_label = QLabel("请听声音并选择对应的图片：")
        self.title_label.setAlignment(Qt.AlignCenter)
        vbox.addWidget(self.title_label)

        # 播放控制
        self.play_btn = QPushButton("播放声音")
        self.play_btn.clicked.connect(self.play_sound)
        vbox.addWidget(self.play_btn, alignment=Qt.AlignCenter)

        # 图片选项布局
        self.image_buttons = []
        hbox = QHBoxLayout()
        for i in range(4):
            btn = QPushButton()
            btn.setFixedSize(200, 200)
            btn.clicked.connect(self.make_checker(i))
            hbox.addWidget(btn)
            self.image_buttons.append(btn)
        vbox.addLayout(hbox)

        # 状态栏
        self.status_label = QLabel(f"当前进度: 0/{len(TEST_DATA)} | 得分: 0")
        vbox.addWidget(self.status_label, alignment=Qt.AlignCenter)

        main_widget.setLayout(vbox)

    def make_checker(self, index):
        """生成答案检查闭包"""

        def checker():
            self.check_answer(index)

        return checker

    def load_question(self):
        """加载当前题目"""
        if self.current_question >= len(TEST_DATA):
            self.show_final_result()
            return

        # 打乱选项顺序
        data = TEST_DATA[self.current_question]
        self.correct_index = 0

        # 设置图片
        for i, btn in enumerate(self.image_buttons):
            pixmap = QPixmap(data["images"][i])
            btn.setIcon(QIcon(pixmap.scaled(180, 180, Qt.KeepAspectRatio)))
            btn.setIconSize(btn.size())

            # 记录正确答案位置
            if data["images"][i] == data["images"][0]:
                self.correct_index = i

        # 重置按钮样式
        for btn in self.image_buttons:
            btn.setStyleSheet("")

        # 更新状态
        self.status_label.setText(
            f"当前进度: {self.current_question + 1}/{len(TEST_DATA)} | 得分: {self.score}"
        )

    def play_sound(self):
        """播放当前题目声音"""
        sound_file = TEST_DATA[self.current_question]["sound"]
        self.mediaPlayer.setMedia(QMediaContent(QUrl.fromLocalFile(sound_file)))
        self.mediaPlayer.play()

    def check_answer(self, selected_index):
        """检查答案并处理"""
        if selected_index == self.correct_index:
            self.score += 1
            self.image_buttons[selected_index].setStyleSheet(
                "background-color: lightgreen; border: 3px solid green;"
            )
            QMessageBox.information(self, "结果", "回答正确！")
        else:
            self.image_buttons[selected_index].setStyleSheet(
                "background-color: pink; border: 3px solid red;"
            )
            self.image_buttons[self.correct_index].setStyleSheet(
                "border: 3px solid green;"
            )
            QMessageBox.warning(self, "结果", "回答错误！")

        # 进入下一题
        self.current_question += 1
        if self.current_question < len(TEST_DATA):
            self.load_question()
        else:
            self.show_final_result()

    def show_final_result(self):
        """显示最终结果"""
        QMessageBox.information(
            self,
            "测试完成",
            f"测试结束！\n最终得分: {self.score}/{len(TEST_DATA)}",
            QMessageBox.Ok
        )
        self.close()
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = QuizApp()
    ex.show()
    sys.exit(app.exec_())


















