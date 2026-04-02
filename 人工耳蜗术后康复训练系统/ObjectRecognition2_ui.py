# -*- coding: utf-8 -*-
from PyQt6 import QtCore, QtGui, QtWidgets
import sys
import random
import os
import time
from PyQt6.QtCore import QUrl, QTimer
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from aip import AipSpeech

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

        # 按钮组件
        self.pushButton = QtWidgets.QPushButton(parent=Form)
        self.pushButton.setGeometry(QtCore.QRect(20, 20, 181, 61))
        font = QtGui.QFont()
        font.setFamily("Nirmala UI")
        font.setPointSize(24)
        self.pushButton.setFont(font)
        self.pushButton.setStyleSheet("font: 24pt \"Nirmala UI\";")
        self.pushButton.setObjectName("pushButton")

        self.pushButton_2 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_2.setGeometry(QtCore.QRect(640, 500, 91, 41))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.pushButton_2.setFont(font)
        self.pushButton_2.setObjectName("pushButton_2")

        # 图片标签
        self.label = QtWidgets.QLabel(parent=Form)
        self.label.setGeometry(QtCore.QRect(50, 299, 131, 131))
        self.label.setScaledContents(True)
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        self.label_2 = QtWidgets.QLabel(parent=Form)
        self.label_2.setGeometry(QtCore.QRect(610, 299, 131, 131))
        self.label_2.setScaledContents(True)
        self.label_2.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        self.label_3 = QtWidgets.QLabel(parent=Form)
        self.label_3.setGeometry(QtCore.QRect(420, 299, 131, 131))
        self.label_3.setScaledContents(True)
        self.label_3.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        self.label_4 = QtWidgets.QLabel(parent=Form)
        self.label_4.setGeometry(QtCore.QRect(230, 299, 131, 131))
        self.label_4.setScaledContents(True)
        self.label_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        # 其他组件
        self.label_5 = QtWidgets.QLabel(parent=Form)
        self.label_5.setGeometry(QtCore.QRect(280, 120, 211, 31))
        self.label_5.setObjectName("label_5")

        self.pushButton_3 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_3.setGeometry(QtCore.QRect(330, 170, 91, 31))
        self.pushButton_3.setObjectName("pushButton_3")

        self.pushButton_4 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_4.setGeometry(QtCore.QRect(440, 170, 91, 31))
        self.pushButton_4.setObjectName("pushButton_4")

        self.challenge_btn = QtWidgets.QPushButton(parent=Form)
        self.challenge_btn.setGeometry(QtCore.QRect(550, 170, 100, 31))
        self.challenge_btn.setObjectName("challenge_btn")

        self.retranslateUi(Form)

        # 初始化变量
        self.current_answer = None
        self.score = 0
        self.total_questions = 0
        self.correct_count = 0
        self.answered = False
        self.challenge_mode = False
        self.expected_order = []
        self.user_selections = []
        self.current_audio_file = None

        # 媒体播放器
        self.media_player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.media_player.setAudioOutput(self.audio_output)

        # 信号连接
        self.pushButton_2.clicked.connect(Form.close)
        self.pushButton_3.clicked.connect(self.start_new_question)
        self.pushButton_4.clicked.connect(self.try_again)
        self.challenge_btn.clicked.connect(self.start_challenge_mode)
        for label in [self.label, self.label_2, self.label_3, self.label_4]:
            label.mousePressEvent = lambda event, l=label: self.on_label_click(l)

        # 题库配置
        self.question_bank = [
            {
                "texts": ["栗子", "离子", "梨子", "李子"],
                "images": {
                    self.label: r"D:\QtDesginer声音与图片\栗子.png",
                    self.label_2: r"D:\QtDesginer声音与图片\离子.png",
                    self.label_3: r"D:\QtDesginer声音与图片\梨子.png",
                    self.label_4: r"D:\QtDesginer声音与图片\李子.png",
                },
                "confusion_level": 4
            },
            {
                "texts": ["杯子", "被子", "本子", "盆子"],
                "images": {
                    self.label: r"D:\QtDesginer声音与图片\杯子.png",
                    self.label_2: r"D:\QtDesginer声音与图片\被子.png",
                    self.label_3: r"D:\QtDesginer声音与图片\本子.png",
                    self.label_4: r"D:\QtDesginer声音与图片\盆子.png",
                },
                "confusion_level": 4
            },
            {
                "texts": ["柿子", "狮子", "石子"],
                "images": {
                    self.label: r"D:\QtDesginer声音与图片\柿子.png",
                    self.label_2: r"D:\QtDesginer声音与图片\狮子.jpg",
                    self.label_3: r"D:\QtDesginer声音与图片\石子.png",

                },
                "confusion_level": 3
            },
            {
                "texts": ["蜂子",  "风子","分子"],
                "images": {
                    self.label: r"D:\QtDesginer声音与图片\蜂子.png",

                    self.label_3: r"D:\QtDesginer声音与图片\风子.png",
                    self.label_4: r"D:\QtDesginer声音与图片\分子.png",

                },
                "confusion_level":3
            }
        ]
        self.current_question = 0

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "听声辨图训练系统"))
        self.pushButton.setText(_translate("Form", "开始训练"))
        self.pushButton_2.setText(_translate("Form", "退出"))
        self.label_5.setText(_translate("Form", "请听声音并选择对应图片："))
        self.pushButton_3.setText(_translate("Form", "播放声音"))
        self.pushButton_4.setText(_translate("Form", "重试"))
        self.challenge_btn.setText(_translate("Form", "极限模式"))

    # 核心功能方法
    def start_new_question(self):
        try:
            self._reset_ui_state()
            question_data = self.question_bank[self.current_question]
            self.current_text = random.choice(question_data["texts"])

            for label, path in question_data["images"].items():
                label.setPixmap(QtGui.QPixmap(path))
                if self.current_text in path:
                    question_data["correct"] = label

            self._shuffle_positions()
            self.generate_and_play_voice(self.current_text)
            self.answered = False

        except Exception as e:
            self.show_error(f"题目加载失败: {str(e)}")

    def on_label_click(self, clicked_label):
        if self.answered:
            return

        if self.challenge_mode:
            self._handle_challenge_mode(clicked_label)
        else:
            self._handle_normal_mode(clicked_label)

    def _handle_challenge_mode(self, clicked_label):
        self.user_selections.append(clicked_label)
        if len(self.user_selections) == len(self.expected_order):
            correct = self.user_selections == self.expected_order
            feedback = "正确！顺序完全匹配！" if correct else f"错误！正确顺序：{'→'.join(self._get_correct_names())}"
            self.show_feedback(feedback, success=correct)
            self._update_score(correct)
            self.challenge_mode = False
            QTimer.singleShot(3000, self.next_question)

    def _handle_normal_mode(self, clicked_label):
        for label in self.question_bank[self.current_question]["images"].keys():
            label.setStyleSheet("")
        clicked_label.setStyleSheet("border: 3px solid blue;")
        self.check_answer(clicked_label)

    def start_challenge_mode(self):
        self.challenge_mode = True
        self.expected_order = []
        self.user_selections = []
        current_group = self.question_bank[self.current_question]
        selected_words = random.sample(current_group["texts"], 3)

        for word in selected_words:
            for label, path in current_group["images"].items():
                if word in path:
                    self.expected_order.append(label)
                    break

        QTimer.singleShot(500, lambda: self.play_sequence(selected_words))

    def play_sequence(self, words, index=0):
        if index < len(words):
            self.generate_and_play_voice(words[index], speed=7)
            QTimer.singleShot(1500, lambda: self.play_sequence(words, index + 1))

    def generate_and_play_voice(self, text, speed=5):
        try:
            self.cleanup_temp_files()
            self.current_audio_file = f"temp_voice_{int(time.time())}.wav"

            result = client.synthesis(text, 'zh', 1, {
                'spd': speed,
                'vol': 6 if self.challenge_mode else 5,
                'per': 3,
                'aue': 6
            })

            if not isinstance(result, dict):
                with open(self.current_audio_file, 'wb') as f:
                    f.write(result)
                self._play_audio()
            else:
                raise Exception("语音合成失败")

        except Exception as e:
            self.show_error(f"语音生成失败：{str(e)}")

    def _play_audio(self):
        self.media_player.stop()
        if os.path.exists(self.current_audio_file):
            self.media_player.setSource(QUrl.fromLocalFile(self.current_audio_file))
            self.media_player.play()

    def check_answer(self, selected_label):
        self.answered = True
        correct_label = self.question_bank[self.current_question]["correct"]

        if selected_label == correct_label:
            selected_label.setStyleSheet("border: 3px solid green;")
            self.correct_count += 1
        else:
            selected_label.setStyleSheet("border: 3px solid red;")
            correct_label.setStyleSheet("border: 3px solid green;")

        self.total_questions += 1
        self.update_score()
        QTimer.singleShot(2000, self.next_question)

    def next_question(self):
        self.current_question = (self.current_question + 1) % len(self.question_bank)
        self.start_new_question()

    def show_feedback(self, message, success=False):
        feedback = QtWidgets.QLabel(parent=self.Form)
        feedback.setGeometry(250, 400, 300, 50)
        feedback.setStyleSheet(f"""
            background: {'#dfd' if success else '#fdd'};
            border-radius: 10px;
            padding: 10px;
            font-size: 14px;
            border: 2px solid {'#4CAF50' if success else '#f44336'};
        """)
        feedback.setText(message)
        feedback.show()
        QTimer.singleShot(3000, feedback.deleteLater)

    def _get_correct_names(self):
        return [self._get_label_text(l) for l in self.expected_order]

    def _get_label_text(self, label):
        current_group = self.question_bank[self.current_question]
        for text, path in current_group["images"].items():
            if path == label.pixmap().cacheKey():
                return text
        return "未知"

    def cleanup_temp_files(self):
        if self.current_audio_file and os.path.exists(self.current_audio_file):
            try:
                os.remove(self.current_audio_file)
            except:
                pass

    def _reset_ui_state(self):
        for label in self.question_bank[self.current_question]["images"].keys():
            label.setStyleSheet("")

    def _shuffle_positions(self):
        positions = [(50, 299), (230, 299), (420, 299), (610, 299)]
        random.shuffle(positions)
        for label, pos in zip(self.question_bank[self.current_question]["images"].keys(), positions):
            label.move(pos[0], pos[1])

    def update_score(self):
        score_text = f"得分: {self.correct_count * 20} | 进度: {self.total_questions}/10 | 正确率: {self.correct_count / max(self.total_questions, 1):.0%}"
        print(score_text)  # 可替换为界面显示

    def show_error(self, message):
        QtWidgets.QMessageBox.critical(self.Form, "错误", message)

    def try_again(self):
        self.generate_and_play_voice(self.current_text)
        self._reset_ui_state()

    def handle_playback_state(self, state):
        if state == QMediaPlayer.PlaybackState.StoppedState:
            self.cleanup_temp_files()


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec())