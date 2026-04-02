from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtCore import QProcess, pyqtSlot
from PyQt6.QtWidgets import QMainWindow, QMessageBox
import sys
import pyaudio
import wave
import random
from aip import AipSpeech
import os
from playsound import playsound

APP_ID = '30882068'
API_KEY = 'afKDxuj1diwk8VDDWiMXUzVV'
SECRET_KEY = 'yuPixQ5heK26PQX0nWMGXLDYAPEAXXRM'

client = AipSpeech(APP_ID, API_KEY, SECRET_KEY)
word_list = ["你好", "谢谢", "再见", "中国", "苹果"]


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(700, 550)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(10)
        MainWindow.setFont(font)
        MainWindow.setStyleSheet("background-color: rgb(170, 255, 255);")
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName("gridLayout")
        self.label = QtWidgets.QLabel(parent=self.centralwidget)
        font = QtGui.QFont()
        font.setFamily("Arial")
        font.setPointSize(12)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.gridLayout.addWidget(self.label, 0, 0, 1, 1)
        self.play_btn = QtWidgets.QPushButton(parent=self.centralwidget)
        self.play_btn.setStyleSheet("border-color: rgb(255, 255, 255);\n"
                                    "gridline-color: rgb(255, 255, 255);")
        self.play_btn.setObjectName("play_btn")
        self.gridLayout.addWidget(self.play_btn, 1, 0, 1, 1)
        self.record_btn = QtWidgets.QPushButton(parent=self.centralwidget)
        self.record_btn.setObjectName("record_btn")
        self.gridLayout.addWidget(self.record_btn, 2, 0, 1, 1)
        self.feedback_text = QtWidgets.QTextEdit(parent=self.centralwidget)
        self.feedback_text.setReadOnly(True)
        self.feedback_text.setObjectName("feedback_text")
        self.gridLayout.addWidget(self.feedback_text, 3, 0, 1, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 700, 22))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "听音复述软件"))
        self.label.setText(_translate("MainWindow", "请点击'播放标准发音'并模仿"))
        self.play_btn.setText(_translate("MainWindow", "播放标准发音"))
        self.record_btn.setText(_translate("MainWindow", "录制发音"))


class PronunciationApp(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.practice_text = ""
        self.recording = False
        self.cleanup()

        # 连接信号与槽
        self.play_btn.clicked.connect(self.generate_and_play_standard)
        self.record_btn.clicked.connect(self.toggle_recording)

    def generate_and_play_standard(self):
        self.practice_text = random.choice(word_list)
        result = client.synthesis(self.practice_text, 'zh', 1, {'vol': 5, 'per': 4})

        if not isinstance(result, dict):
            with open('standard.mp3', 'wb') as f:
                f.write(result)
            self.play_audio('standard.mp3')
        else:
            QMessageBox.warning(self, '错误', '生成发音失败')

    def play_audio(self, filename):
        if os.path.exists(filename):
            playsound(filename)

    def toggle_recording(self):
        if not self.recording:
            self.record_btn.setText("停止录制")
            self.start_recording()
        else:
            self.record_btn.setText("录制发音")
            self.stop_recording()
            self.evaluate_pronunciation()

    def start_recording(self):
        self.recording = True
        self.frames = []
        self.p = pyaudio.PyAudio()

        self.stream = self.p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=1024,
            stream_callback=self.audio_callback
        )
        self.stream.start_stream()

    def audio_callback(self, in_data, frame_count, time_info, status):
        self.frames.append(in_data)
        return (in_data, pyaudio.paContinue)

    def stop_recording(self):
        self.recording = False
        self.stream.stop_stream()
        self.stream.close()
        self.p.terminate()

        with wave.open('user_recording.wav', 'wb') as wf:
            wf.setnchannels(1)
            wf.setsampwidth(self.p.get_sample_size(pyaudio.paInt16))
            wf.setframerate(16000)
            wf.writeframes(b''.join(self.frames))

    def evaluate_pronunciation(self):
        try:
            with open('user_recording.wav', 'rb') as f:
                audio_data = f.read()

            result = client.asr(audio_data, 'wav', 16000, {'dev_pid': 1537})
            if result['err_no'] == 0:
                user_text = result['result'][0]
                similarity = "完全正确" if user_text == self.practice_text else "需要改进"
                feedback = f"标准文本：{self.practice_text}\n识别结果：{user_text}\n评分：{similarity}"
                self.feedback_text.setPlainText(feedback)
            else:
                self.feedback_text.setPlainText("识别失败，请重试")
        except Exception as e:
            QMessageBox.critical(self, "错误", str(e))

    def cleanup(self):
        files = ["user_recording.wav", "standard.mp3"]
        for f in files:
            if os.path.exists(f):
                os.remove(f)

    def closeEvent(self, event):
        self.cleanup()
        event.accept()


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = PronunciationApp()
    window.show()
    sys.exit(app.exec())