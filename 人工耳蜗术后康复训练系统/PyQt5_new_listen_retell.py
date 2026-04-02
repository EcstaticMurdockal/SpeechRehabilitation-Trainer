import numpy as np
from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtCore import QUrl
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtWidgets import QMainWindow, QMessageBox
import sys
import pyaudio
import wave
import random
from aip import AipSpeech
import os
import Levenshtein
# 百度语音配置
APP_ID = '115593480'
API_KEY = 'C8ZQ93gnW9whFLwT3Kn0pUSg'
SECRET_KEY = 'j7xJkKbALArn7DGNWb8R4zAqaB76l4To '
client = AipSpeech(APP_ID, API_KEY, SECRET_KEY)
word_list = ["生活就像海洋，只有意志坚强的人才能到达彼岸", "知足是天赋的财富，奢侈是人为的贫穷", "有理想在的地方，地狱就是天堂。有希望在的地方，痛苦也成欢乐", "生活得最有意义的人，并不就是年岁活得最长的人，而是对生活最有感受的人。", "人生的态度是，抱最大的希望，尽最大的努力，做最坏的打算"]


from PyQt6 import QtCore, QtGui, QtWidgets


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
        self.pushButton0 = QtWidgets.QPushButton(parent=Form)
        self.pushButton0.setGeometry(QtCore.QRect(0, 0, 161, 51))
        font = QtGui.QFont()
        font.setFamily("Nirmala UI")
        font.setPointSize(24)
        font.setBold(False)
        font.setItalic(False)
        self.pushButton0.setFont(font)
        self.pushButton0.setStyleSheet("\n"
"font: 24pt \"Nirmala UI\";")
        self.pushButton0.setObjectName("pushButton0")
        self.pushButton = QtWidgets.QPushButton(parent=Form)
        self.pushButton.setGeometry(QtCore.QRect(630, 530, 91, 41))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.pushButton.setFont(font)
        self.pushButton.setObjectName("pushButton")
        self.star3 = QtWidgets.QLabel(parent=Form)
        self.star3.setGeometry(QtCore.QRect(250, 520, 51, 51))
        self.star3.setText("")
        self.star3.setPixmap(QtGui.QPixmap("../../捕获.PNG"))
        self.star3.setScaledContents(True)
        self.star3.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.star3.setObjectName("star3")
        self.label_5 = QtWidgets.QLabel(parent=Form)
        self.label_5.setGeometry(QtCore.QRect(270, 40, 211, 31))
        self.label_5.setStyleSheet("请听声音并选择对应的图片:rgb(255, 255, 255)")
        self.label_5.setObjectName("label_5")
        self.record_btn = QtWidgets.QPushButton(parent=Form)
        self.record_btn.setGeometry(QtCore.QRect(30, 80, 681, 31))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.record_btn.setFont(font)
        self.record_btn.setStyleSheet("\n"
"border-color: rgb(0, 170, 255);")
        self.record_btn.setObjectName("record_btn")
        self.star2 = QtWidgets.QLabel(parent=Form)
        self.star2.setGeometry(QtCore.QRect(200, 520, 51, 51))
        self.star2.setText("")
        self.star2.setPixmap(QtGui.QPixmap("../../捕获.PNG"))
        self.star2.setScaledContents(True)
        self.star2.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.star2.setObjectName("star2")
        self.star1 = QtWidgets.QLabel(parent=Form)
        self.star1.setGeometry(QtCore.QRect(150, 520, 51, 51))
        self.star1.setText("")
        self.star1.setPixmap(QtGui.QPixmap("../../捕获.PNG"))
        self.star1.setScaledContents(True)
        self.star1.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.star1.setObjectName("star1")
        self.star4 = QtWidgets.QLabel(parent=Form)
        self.star4.setGeometry(QtCore.QRect(300, 520, 51, 51))
        self.star4.setText("")
        self.star4.setPixmap(QtGui.QPixmap("../../捕获.PNG"))
        self.star4.setScaledContents(True)
        self.star4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.star4.setObjectName("star4")
        self.star5 = QtWidgets.QLabel(parent=Form)
        self.star5.setGeometry(QtCore.QRect(350, 520, 51, 51))
        self.star5.setText("")
        self.star5.setPixmap(QtGui.QPixmap("../../捕获.PNG"))
        self.star5.setScaledContents(True)
        self.star5.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.star5.setObjectName("star5")
        self.star_correcter = QtWidgets.QLabel(parent=Form)
        self.star_correcter.setGeometry(QtCore.QRect(50, 530, 100, 31))
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(16)
        self.star_correcter.setFont(font)
        self.star_correcter.setObjectName("star_correcter")
        self.pushButton_3 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_3.setGeometry(QtCore.QRect(580, 10, 151, 41))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.pushButton_3.setFont(font)
        self.pushButton_3.setObjectName("pushButton_3")
        self.play_btn = QtWidgets.QPushButton(parent=Form)
        self.play_btn.setGeometry(QtCore.QRect(30, 120, 681, 31))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.play_btn.setFont(font)
        self.play_btn.setStyleSheet("\n"
"border-color: rgb(0, 170, 255);")
        self.play_btn.setObjectName("play_btn")
        self.feedback_text = QtWidgets.QTextEdit(parent=Form)
        self.feedback_text.setGeometry(QtCore.QRect(30, 170, 671, 301))
        self.feedback_text.setReadOnly(True)
        self.feedback_text.setObjectName("feedback_text")

        self.retranslateUi(Form)
        self.pushButton.clicked.connect(Form.close) # type: ignore
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Form"))
        self.pushButton0.setText(_translate("Form", "听声辨图"))
        self.pushButton.setText(_translate("Form", "返回"))
        self.label_5.setText(_translate("Form", "<html><head/><body><p><span style=\" font-size:11pt;\">请点击\'播放标准发音\'并模仿</span></p></body></html>"))
        self.record_btn.setText(_translate("Form", "录制发音"))
        self.star_correcter.setText(_translate("Form", "星级评分："))
        self.pushButton_3.setText(_translate("Form", "重新开始"))
        self.play_btn.setText(_translate("Form", "播放标准发音"))




class PronunciationApp(QMainWindow, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.practice_text = ""
        self.recording = False

        # 初始化媒体播放系统
        self.media_player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.media_player.setAudioOutput(self.audio_output)
        self.audio_output.setVolume(0.6)  # 初始音量设为60%

        # 连接信号与槽
        self.play_btn.clicked.connect(self.generate_and_play_standard)
        self.record_btn.clicked.connect(self.toggle_recording)
        self.pushButton.clicked.connect(self.close)
        self.pushButton_3.clicked.connect(self.restart_program)

        # 初始化文件系统
        self.cleanup()
        self.check_dependencies()

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "语音复述训练系统"))
        self.pushButton_2.setText(_translate("Form", "听写复述"))
        self.label.setText(_translate("Form", "请点击'播放标准发音'并模仿"))
        self.pushButton.setText(_translate("Form", "返回"))
        self.record_btn.setText(_translate("Form", "录制发音"))
        self.play_btn.setText(_translate("Form", "播放标准发音"))
        self.pushButton_3.setText(_translate("Form", "再来一遍"))


class PronunciationApp(QMainWindow, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.practice_text = ""
        self.recording = False

        # 初始化媒体播放系统
        self.media_player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.media_player.setAudioOutput(self.audio_output)
        self.audio_output.setVolume(0.6)  # 初始音量设为60%

        # 连接信号与槽
        self.play_btn.clicked.connect(self.generate_and_play_standard)
        self.record_btn.clicked.connect(self.toggle_recording)
        self.pushButton.clicked.connect(self.close)
        self.pushButton_3.clicked.connect(self.restart_program)

        # 初始化文件系统
        self.cleanup()
        self.check_dependencies()

    def check_dependencies(self):
        """检查依赖组件"""
        try:
            test_stream = pyaudio.PyAudio().open(
                format=pyaudio.paInt16,
                channels=1,
                rate=16000,
                input=True,
                frames_per_buffer=1024
            )
            test_stream.close()
        except Exception as e:
            QMessageBox.critical(self, "硬件错误",
                                 f"无法访问录音设备：{str(e)}\n请检查麦克风连接")

    def generate_and_play_standard(self):
        """生成并播放标准发音"""
        self.practice_text = random.choice(word_list)
        try:
            result = client.synthesis(self.practice_text, 'zh', 1, {
                'vol': 5,
                'per': 4,
                'aue': 6  # 生成WAV格式
            })
            if not isinstance(result, dict):
                output_file = 'standard.wav'
                with open(output_file, 'wb') as f:
                    f.write(result)
                self.play_audio(output_file)
            else:
                QMessageBox.warning(self, '错误', '生成发音失败')
        except Exception as e:
            QMessageBox.critical(self, "错误", f"生成发音时出现异常：{str(e)}")

    def play_audio(self, filename):
        """使用Qt播放器播放音频"""
        if os.path.exists(filename):
            file_url = QUrl.fromLocalFile(os.path.abspath(filename))
            self.media_player.setSource(file_url)
            self.media_player.play()
            # 检查播放错误
            self.media_player.errorOccurred.connect(self.handle_play_error)
        else:
            QMessageBox.warning(self, "错误", "音频文件不存在")

    def handle_play_error(self, error):
        """处理播放错误"""
        QMessageBox.critical(self, "播放错误", f"播放音频时出现错误：{self.media_player.errorString()}")

    def toggle_recording(self):
        """切换录音状态"""
        if not self.recording:
            self.record_btn.setText("停止录制")
            self.start_recording()
            self.feedback_text.clear()
        else:
            self.record_btn.setText("录制发音")
            self.stop_recording()
            self.evaluate_pronunciation()

    def start_recording(self):
        """开始录音"""
        self.recording = True
        self.frames = []
        self.p = pyaudio.PyAudio()
        try:
            self.stream = self.p.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=16000,
                input=True,
                frames_per_buffer=1024,
                stream_callback=self.audio_callback
            )
            self.stream.start_stream()
        except Exception as e:
            QMessageBox.critical(self, "录音错误", f"开始录音时出现异常：{str(e)}")
            self.recording = False

    def audio_callback(self, in_data, frame_count, time_info, status):
        """音频采集回调"""
        self.frames.append(in_data)
        return (in_data, pyaudio.paContinue)

    def stop_recording(self):
        """停止录音"""
        self.recording = False
        try:
            if self.stream.is_active():
                self.stream.stop_stream()
            self.stream.close()
            self.p.terminate()

            with wave.open('user_recording.wav', 'wb') as wf:
                wf.setnchannels(1)
                wf.setsampwidth(self.p.get_sample_size(pyaudio.paInt16))
                wf.setframerate(16000)
                wf.writeframes(b''.join(self.frames))
        except Exception as e:
            QMessageBox.critical(self, "录音错误", f"停止录音时出现异常：{str(e)}")

    def evaluate_pronunciation(self):
        try:
            if not os.path.exists('user_recording.wav'):
                QMessageBox.warning(self, "错误", "未找到录音文件")
                return

            with open('user_recording.wav', 'rb') as f:
                audio_data = f.read()

            # 修正字典语法
            result = client.asr(audio_data, 'wav', 16000, {'dev_pid': 1537})

            if result['err_no'] == 0:
                user_text = result['result'][0]
                similarity_score = Levenshtein.ratio(self.practice_text, user_text)
                accuracy = similarity_score * 100  # 转换为百分比

                # 修正条件判断格式
                if accuracy >= 75:
                    similarity = "完全正确"
                elif 85 > accuracy >= 50:
                    similarity = "比较正确"
                else:
                    similarity = "需要改进"

                # 修正字符串格式化
                feedback = f"标准文本：{self.practice_text}\n识别结果：{user_text}\n评分：{similarity}\n相似度：{int(accuracy)}%"
                self.feedback_text.setPlainText(feedback)

                # 修正显示逻辑
                self.star1.setVisible(accuracy >= 20)
                self.star2.setVisible(accuracy >= 40)
                self.star3.setVisible(accuracy >= 60)
                self.star4.setVisible(accuracy >= 80)
                self.star5.setVisible(accuracy >= 95)
                self.star_correcter.show()

            else:
                # 修正字符串语法
                self.feedback_text.setPlainText(f"识别失败，错误码：{result['err_no']}")

        except Exception as e:
            # 修正错误提示格式
            QMessageBox.critical(self, "错误", f"评估发音时出现异常：{str(e)}")

    def cleanup(self):
        """清理临时文件"""
        # 停止媒体播放器并重置源
        self.media_player.stop()
        self.media_player.setSource(QUrl())

        files = ["user_recording.wav", "standard.wav"]
        for f in files:
            if os.path.exists(f):
                try:
                    os.remove(f)
                except Exception as e:
                    print(f"删除文件失败：{str(e)}")

    def closeEvent(self, event):
        """窗口关闭事件处理"""
        self.cleanup()
        event.accept()

    def restart_program(self):
        """重新开始程序"""
        self.cleanup()
        self.generate_and_play_standard()
        self.feedback_text.clear()
        self.record_btn.setText("录制发音")
        self.recording = False


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    # 设置全局字体
    font = QtGui.QFont()
    font.setFamily("Arial")
    font.setPointSize(10)
    app.setFont(font)

    window = PronunciationApp()
    window.show()
    sys.exit(app.exec())