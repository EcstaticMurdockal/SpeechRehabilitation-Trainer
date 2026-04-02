from PyQt6 import QtCore, QtGui, QtWidgets
import sys
import random
import os
from PyQt6.QtCore import QUrl, QTimer
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from aip import AipSpeech
import time

# 百度语音配置
APP_ID = '115593480'
API_KEY = 'C8ZQ93gnW9whFLwT3Kn0pUSg'
SECRET_KEY = 'j7xJkKbALArn7DGNWb8R4zAqaB76l4To'
client = AipSpeech(APP_ID, API_KEY, SECRET_KEY)


class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(800, 600)
        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(170, 255, 255))
        brush.setStyle(QtCore.Qt.BrushStyle.SolidPattern)
        palette.setBrush(QtGui.QPalette.ColorGroup.Active, QtGui.QPalette.ColorRole.Window, brush)
        brush = QtGui.QBrush(QtGui.QColor(170, 255, 255))
        brush.setStyle(QtCore.Qt.BrushStyle.SolidPattern)
        palette.setBrush(QtGui.QPalette.ColorGroup.Inactive, QtGui.QPalette.ColorRole.Window, brush)
        brush = QtGui.QBrush(QtGui.QColor(240, 240, 240))
        brush.setStyle(QtCore.Qt.BrushStyle.SolidPattern)
        palette.setBrush(QtGui.QPalette.ColorGroup.Disabled, QtGui.QPalette.ColorRole.Window, brush)
        Form.setPalette(palette)
        self.pushButton = QtWidgets.QPushButton(parent=Form)
        self.pushButton.setGeometry(QtCore.QRect(20, 20, 181, 61))
        font = QtGui.QFont()
        font.setFamily("Nirmala UI")
        font.setPointSize(24)
        font.setBold(False)
        font.setItalic(False)
        self.pushButton.setFont(font)
        self.pushButton.setStyleSheet("\n"
                                      "font: 24pt \"Nirmala UI\";")
        self.pushButton.setObjectName("pushButton")
        self.pushButton_2 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_2.setGeometry(QtCore.QRect(640, 500, 91, 41))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.pushButton_2.setFont(font)
        self.pushButton_2.setObjectName("pushButton_2")
        self.label = QtWidgets.QLabel(parent=Form)
        self.label.setGeometry(QtCore.QRect(20, 310, 120, 120))
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap("../项目图片与音频/鸟.png"))
        self.label.setScaledContents(True)
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(parent=Form)
        self.label_2.setGeometry(QtCore.QRect(470, 310, 120, 120))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap("../项目图片与音频/火车.jpg"))
        self.label_2.setScaledContents(True)
        self.label_2.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(parent=Form)
        self.label_3.setGeometry(QtCore.QRect(320, 310, 120, 120))
        self.label_3.setText("")
        self.label_3.setPixmap(QtGui.QPixmap("../项目图片与音频/雨.png"))
        self.label_3.setScaledContents(True)
        self.label_3.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(parent=Form)
        self.label_4.setGeometry(QtCore.QRect(170, 310, 120, 120))
        self.label_4.setText("")
        self.label_4.setPixmap(QtGui.QPixmap("../项目图片与音频/流水.jpg"))
        self.label_4.setScaledContents(True)
        self.label_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_4.setObjectName("label_4")
        self.label_5 = QtWidgets.QLabel(parent=Form)
        self.label_5.setGeometry(QtCore.QRect(280, 120, 211, 31))
        self.label_5.setStyleSheet("请听声音并选择对应的图片:rgb(255, 255, 255)")
        self.label_5.setObjectName("label_5")
        self.pushButton_3 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_3.setGeometry(QtCore.QRect(330, 170, 91, 31))
        self.pushButton_3.setStyleSheet("\n"
                                        "border-color: rgb(0, 170, 255);")
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_4 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_4.setGeometry(QtCore.QRect(440, 170, 91, 31))
        self.pushButton_4.setObjectName("pushButton_4")
        self.label_6 = QtWidgets.QLabel(parent=Form)
        self.label_6.setGeometry(QtCore.QRect(620, 310, 121, 120))
        self.label_6.setText("")
        self.label_6.setPixmap(QtGui.QPixmap("../项目图片与音频/稻田.png"))
        self.label_6.setScaledContents(True)
        self.label_6.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_6.setObjectName("label_6")
        self.submit_btn = QtWidgets.QPushButton(parent=Form)
        self.submit_btn.setGeometry(QtCore.QRect(220, 170, 91, 31))
        self.submit_btn.setObjectName("submit_btn")

        self.retranslateUi(Form)
        self.pushButton_2.clicked.connect(Form.close)  # type: ignore
        QtCore.QMetaObject.connectSlotsByName(Form)

        self.current_answer = None
        self.score = 0
        self.total_questions = 0
        self.correct_count = 0
        self.answered = False  # 新增：标记是否已回答

        # 初始化媒体播放器
        self.media_player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.media_player.setAudioOutput(self.audio_output)

        # 连接信号
        self.pushButton_4.clicked.connect(self.try_again)
        self.pushButton_3.clicked.connect(self.start_new_question)

        # 修改点击事件处理（关键修改）
        for label in [self.label, self.label_2, self.label_3, self.label_4, self.label_6]:
            label.mousePressEvent = lambda event, l=label: self.on_label_click(l)

        # 初始化游戏数据
        self.Form = Form
        self.selected_labels = []
        self.question_bank = [
            {
                "texts": ["鸟", "火车", "雨", "流水", "稻田"],
                "images": {
                    self.label: r"D:\QtDesginer声音与图片\鸟.png",
                    self.label_2: r"D:\QtDesginer声音与图片\火车.jpg",
                    self.label_3: r"D:\QtDesginer声音与图片\雨.png",
                    self.label_4: r"D:\QtDesginer声音与图片\流水.jpg",
                    self.label_6: r"D:\QtDesginer声音与图片\稻田.png"
                }
            },
            {
                "texts": ["乌龟", "蛐蛐", "稻田鸟", "稻谷", "稻田"],
                "images": {
                    self.label: r"D:\QtDesginer声音与图片\乌龟.png",
                    self.label_2: r"D:\QtDesginer声音与图片\蛐蛐.png",
                    self.label_3: r"D:\QtDesginer声音与图片\稻田鸟jpg",
                    self.label_4: r"D:\QtDesginer声音与图片\稻谷.png",
                    self.label_6: r"D:\QtDesginer声音与图片\稻田.png"
                }
            },
            {
                "texts": ["菠菜", "胡萝卜", "西红柿", "黄瓜", "土豆"],
                "images": {
                    self.label: r"D:\QtDesginer声音与图片\菠菜.jpg",
                    self.label_2: r"D:\QtDesginer声音与图片\胡萝卜.png",
                    self.label_3: r"D:\QtDesginer声音与图片\西红柿.png",
                    self.label_4: r"D:\QtDesginer声音与图片\黄瓜.png",
                    self.label_6: r"D:\QtDesginer声音与图片\土豆.png"
                }
            },
            {
                "texts": ["香蕉", "菠萝", "葡萄", "西瓜", "哈密瓜"],
                "images": {
                    self.label: r"D:\QtDesginer声音与图片\香蕉.png",
                    self.label_2: r"D:\QtDesginer声音与图片\菠萝.png",
                    self.label_3: r"D:\QtDesginer声音与图片\葡萄.png",
                    self.label_4: r"D:\QtDesginer声音与图片\西瓜.png",
                    self.label_6: r"D:\QtDesginer声音与图片\哈密瓜.png"
                }
            },
            {
                "texts": ["汽车", "飞机", "电动车", "火车", "轮船"],
                "images": {
                    self.label: r"D:\QtDesginer声音与图片\汽车.jpg",
                    self.label_2: r"D:\QtDesginer声音与图片\飞机.jpg",
                    self.label_3: r"D:\QtDesginer声音与图片\电动车.png",
                    self.label_4: r"D:\QtDesginer声音与图片\火车.jpg",
                    self.label_6: r"D:\QtDesginer声音与图片\轮船.jpg"
                }
            }
        ]
        self.current_question = 0
        self.media_players = []

        # 连接正确的信号
        self.submit_btn.clicked.connect(self.check_answer)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.pushButton.setText(_translate("Form", "听声辨图"))
        self.pushButton_2.setText(_translate("Form", "返回"))
        self.label_5.setText(_translate("Form",
                                        "<html><head/><body><p><span style=\" font-size:12pt;\">请听声音并选择对应的图片:</span></p></body></html>"))
        self.pushButton_3.setText(_translate("Form", "声音按钮"))
        self.pushButton_4.setText(_translate("Form", "重试"))
        self.submit_btn.setText(_translate("Form", "确定"))

    def on_label_click(self, clicked_label):
        """处理标签点击事件（关键修改）"""
        if self.answered:
            return

        # 清除所有边框
        for label in self.question_bank[self.current_question]["images"].keys():
            label.setStyleSheet("")

        # 显示选择效果
        clicked_label.setStyleSheet("border: 3px solid blue;")

        # 立即验证答案
        self.check_answer(clicked_label)

    def start_new_question(self):
        """开始新题目"""
        try:
            # 清除旧状态
            self.selected_labels = []
            for label in self.question_bank[self.current_question]["images"].keys():
                label.setStyleSheet("")

            # 获取当前题目数据
            question_data = self.question_bank[self.current_question]

            # 随机选择文本
            self.current_text = random.choice(question_data["texts"])
            # 根据随机选择的文本生成正确答案
            for label, image_path in question_data["images"].items():
                if self.current_text in image_path:
                    question_data["correct"] = label
                    break

            # 更新图片
            for label, image_path in question_data["images"].items():
                label.setPixmap(QtGui.QPixmap(image_path))

            # 随机排列位置
            labels = list(question_data["images"].keys())
            positions = [(20, 320), (170, 320), (340, 320), (510, 320), (670, 320)]
            random.shuffle(positions)
            for label, pos in zip(labels, positions):
                label.move(pos[0], pos[1])

            # 生成并播放语音
            self.generate_and_play_voice(self.current_text)

            self.answered = False

        except Exception as e:
            self.show_error(f"题目加载失败: {str(e)}")

    def handle_playback_state(self, state):
        """处理播放状态变化"""
        try:
            if state == QMediaPlayer.PlaybackState.StoppedState:
                if hasattr(self, 'current_audio_file') and self.current_audio_file:
                    if os.path.exists(self.current_audio_file):
                        os.remove(self.current_audio_file)
                    self.current_audio_file = None
                    self.media_player.playbackStateChanged.disconnect()
        except Exception as e:
            print(f"文件清理失败: {str(e)}")

    def generate_and_play_voice(self, text):
        try:
            # 清理之前的临时文件
            self.cleanup_temp_files()

            # 生成唯一文件名
            timestamp = str(int(time.time()))
            self.current_audio_file = f"temp_voice_{timestamp}.wav"

            # 生成语音
            result = client.synthesis(
                text, 'zh', 1,
                {'vol': 5, 'per': 4, 'aue': 6}
            )

            if not isinstance(result, dict):
                with open(self.current_audio_file, 'wb') as f:
                    f.write(result)

                # 连接播放完成信号
                self.media_player.playbackStateChanged.connect(self.handle_playback_state)
                self.play_sound(self.current_audio_file)
            else:
                raise Exception("语音合成失败")

        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self.Form,
                "错误",
                f"语音生成失败：{str(e)}",
                QtWidgets.QMessageBox.StandardButton.Ok
            )

    def play_sound(self, sound_file):
        """播放单个声音文件"""
        try:
            # 停止之前的播放
            if self.media_player:
                self.media_player.stop()

            # 验证文件路径
            if not os.path.exists(sound_file):
                raise FileNotFoundError(f"音频文件缺失: {sound_file}")

            # 配置播放器
            self.media_player.errorOccurred.connect(lambda error, fp=sound_file:
                                                    self.show_error(f"播放错误[{fp}]: {error.name}"))
            self.audio_output.setVolume(0.8)  # 设置默认音量
            self.media_player.setAudioOutput(self.audio_output)
            self.media_player.setSource(QUrl.fromLocalFile(sound_file))

            # 播放声音
            self.media_player.play()

        except Exception as e:
            self.show_error(f"播放失败: {str(e)}")

    def cleanup_temp_files(self):
        """清理所有临时音频文件"""
        temp_files = [f for f in os.listdir() if f.startswith("temp_voice_")]
        for f in temp_files:
            try:
                os.remove(f)
            except Exception as e:
                print(f"临时文件清理失败: {str(e)}")

    def check_answer(self, selected_label):
        """验证答案（关键修改）"""
        if self.answered:
            return

        self.answered = True
        correct_label = self.question_bank[self.current_question]["correct"]

        # 显示正确/错误效果
        if selected_label == correct_label:
            selected_label.setStyleSheet("border: 3px solid green;")
            self.correct_count += 1
        else:
            selected_label.setStyleSheet("border: 3px solid red;")
            correct_label.setStyleSheet("border: 3px solid green;")  # 显示正确答案

        self.total_questions += 1
        self.update_score()

        QTimer.singleShot(2000, self.next_question)

    def next_question(self):
        """切换到下一题"""
        self.current_question = (self.current_question + 1) % len(self.question_bank)
        self.start_new_question()

    def play_feedback_sound(self, is_correct):
        """播放反馈音效"""
        sound_file = r"D:\sound\correct.mp3" if is_correct else r"D:\sound\wrong.mp3"
        if os.path.exists(sound_file):
            feedback_player = QMediaPlayer()
            audio_output = QAudioOutput()
            feedback_player.setAudioOutput(audio_output)
            feedback_player.setSource(QUrl.fromLocalFile(sound_file))
            feedback_player.play()
            self.media_players.append(feedback_player)

    def update_score(self):
        """更新分数显示"""
        score_text = f"分数: {self.correct_count * 20} | 进度: {self.total_questions}/5 | 正确: {self.correct_count}"
        # 这里假设你有一个 score_label 用于显示分数，需要在 UI 中添加
        # self.score_label.setText(score_text)

    def show_error(self, message):
        """显示错误信息"""
        QtWidgets.QMessageBox.critical(
            self.Form,
            "错误",
            message,
            QtWidgets.QMessageBox.StandardButton.Ok
        )
        self.start_new_question()

    def try_again(self):
        """重置当前题目"""
        self.selected_labels = []
        self.generate_and_play_voice(self.current_text)
        for label in [self.label, self.label_2, self.label_3, self.label_4, self.label_6]:
            label.setStyleSheet("")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec())
