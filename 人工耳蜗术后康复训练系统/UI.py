from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6 import QtCore, QtGui, QtWidgets
import sys
import pyaudio
import wave
import random
from aip import AipSpeech
import os
from PyQt6.QtCore import QUrl
import  Levenshtein
# --- 百度语音配置 ---
APP_ID = '30882068'
API_KEY = 'afKDxuj1diwk8VDDWiMXUzVV'
SECRET_KEY = 'yuPixQ5heK26PQX0nWMGXLDYAPEAXXRM'
client = AipSpeech(APP_ID, API_KEY, SECRET_KEY)
word_list = ["你好", "谢谢", "再见", "中国", "苹果"]

# --- 原有UI导入 ---
from login_ui import Ui_Form as A_Ui
from menu_ui import Ui_Form as B_Ui
from SoundDirection_ui import Ui_Form as C_Ui
from LanguageIdentification_ui import Ui_Form as D_Ui
from ObjectRecognition_ui import Ui_Form as E_Ui
from     import Ui_Form as F_Ui


# --- 主窗口定义 ---
class AUi(QtWidgets.QMainWindow, A_Ui):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


class BUi(QtWidgets.QMainWindow, B_Ui):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


class CUi(QtWidgets.QMainWindow, C_Ui):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


class DUi(QtWidgets.QMainWindow, D_Ui):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


class EUi(QtWidgets.QMainWindow, E_Ui):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


class FUi(QtWidgets.QMainWindow, F_Ui):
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
        """
        检查依赖组件，主要是检查录音设备是否可用
        """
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
        """
        生成并播放标准发音
        从 word_list 中随机选择一个单词，调用百度语音合成 API 生成音频并播放
        """
        self.practice_text = random.choice(word_list)
        try:
            result = client.synthesis(self.practice_text, 'zh', 1, {
                'vol': 5,
                'per': 4,
                'aue': 6  # 生成WAV格式
            })
            if not isinstance(result, dict):
                output_file ='standard.wav'
                with open(output_file, 'wb') as f:
                    f.write(result)
                self.play_audio(output_file)
            else:
                QMessageBox.warning(self, '错误', '生成发音失败')
        except Exception as e:
            QMessageBox.critical(self, "错误", f"生成发音时出现异常：{str(e)}")

    def play_audio(self, filename):
        """
        使用Qt播放器播放音频
        :param filename: 音频文件路径
        """
        if os.path.exists(filename):
            file_url = QtCore.QUrl.fromLocalFile(os.path.abspath(filename))
            self.media_player.setSource(file_url)
            self.media_player.play()
        else:
            QMessageBox.warning(self, "错误", "音频文件不存在")

    def toggle_recording(self):
        """
        切换录音状态
        点击按钮时，根据当前录音状态，切换为开始或停止录音
        """
        if not self.recording:
            self.record_btn.setText("停止录制")
            self.start_recording()
            self.feedback_text.clear()
        else:
            self.record_btn.setText("录制发音")
            self.stop_recording()
            self.evaluate_pronunciation()

    def start_recording(self):
        """
        开始录音
        初始化录音相关参数并开始录制音频
        """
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
        """
        音频采集回调函数
        将采集到的音频数据添加到 frames 列表中
        :param in_data: 音频数据
        :param frame_count: 帧数
        :param time_info: 时间信息
        :param status: 状态信息
        :return: 返回音频数据和继续录音的标志
        """
        self.frames.append(in_data)
        return (in_data, pyaudio.paContinue)

    def stop_recording(self):
        """
        停止录音
        停止录音流，关闭相关资源，并将录制的音频保存为文件
        """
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
        """
        清理临时文件
        停止媒体播放器并重置源，删除录制的音频文件和标准发音文件
        """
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
        """
        窗口关闭事件处理
        在窗口关闭时，清理临时文件
        :param event: 关闭事件对象
        """
        self.cleanup()
        event.accept()

    def restart_program(self):
        """
        重新开始程序
        清理临时文件，重新生成并播放标准发音，清空反馈文本，重置录音按钮状态和录音标志
        """
        self.cleanup()
        self.generate_and_play_standard()
        self.feedback_text.clear()
        self.record_btn.setText("录制发音")
        self.recording = False


# --- 主程序逻辑 ---
if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)

    # 初始化所有窗口
    a = AUi()
    b = BUi()
    c = CUi()
    d = DUi()
    e = EUi()
    f = FUi()  # 使用增强后的语音窗口

    # 信号连接
    a.pushButton.clicked.connect(lambda: [a.hide(), b.show()])
    b.pushButton_5.clicked.connect(lambda: [b.hide(), a.show()])
    b.pushButton.clicked.connect(lambda: [b.hide(), c.show()])
    c.pushButton_2.clicked.connect(lambda: [c.hide(), b.show()])
    b.pushButton_2.clicked.connect(lambda: [b.hide(), d.show()])
    d.pushButton_2.clicked.connect(lambda: [d.hide(), b.show()])
    b.pushButton_3.clicked.connect(lambda: [b.hide(), e.show()])
    e.pushButton_2.clicked.connect(lambda: [e.hide(), b.show()])
    b.pushButton_4.clicked.connect(lambda: [b.hide(), f.show()])  # 打开语音窗口
    f.pushButton.clicked.connect(lambda: [f.hide(), b.show()])  # 返回主菜单

    a.show()
    sys.exit(app.exec())