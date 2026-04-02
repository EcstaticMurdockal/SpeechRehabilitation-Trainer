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
import Levenshtein
from PyQt6 import QtCore, QtGui, QtWidgets
import sys
import random
import os
from PyQt6.QtCore import QUrl, QTimer
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
# --- 百度语音配置 ---
APP_ID = '115593480'
API_KEY = 'C8ZQ93gnW9whFLwT3Kn0pUSg'
SECRET_KEY = 'j7xJkKbALArn7DGNWb8R4zAqaB76l4To '
client = AipSpeech(APP_ID, API_KEY, SECRET_KEY)
word_list = ["生活就像海洋，只有意志坚强的人才能到达彼岸", "知足是天赋的财富，奢侈是人为的贫穷", "有理想在的地方，地狱就是天堂。有希望在的地方，痛苦也成欢乐", "生活得最有意义的人，并不就是年岁活得最长的人，而是对生活最有感受的人。", "人生的态度是，抱最大的希望，尽最大的努力，做最坏的打算"]


# --- 原有UI导入 ---
from login_ui import Ui_Form as A_Ui
from menu_ui import Ui_Form as B_Ui
from SoundDirection_ui import Ui_Form as C_Ui
from ObjectRecognition_difficrlt_ui import Ui_Form as D_Ui
from ObjectRecognition_ui import Ui_Form as E_Ui
from PyQt5_new_listen_retell import Ui_Form as F_Ui
from ObjectRecognition1_ui import Ui_Form as G_Ui
from ObjectRecognition2_ui import Ui_Form as H_Ui
from ObjectRecognition3_ui import Ui_Form as I_Ui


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
        self.selected_labels = []
        self.question_bank = [
            {
                "sounds": [  # 使用绝对路径
                    r"C:\Users\Administrator\Desktop\项目图片与音频\鸟鸣微雨声.mp3"
                ],
                "correct": [self.label, self.label_3, self.label_2, self.label_4],
                "images": {
                    self.label: r"C:\Users\Administrator\Desktop\项目图片与音频\鸟.png",
                    self.label_2: r"C:\Users\Administrator\Desktop\项目图片与音频\火车.jpg",
                    self.label_3: r"C:\Users\Administrator\Desktop\项目图片与音频\雨.png",
                    self.label_4: r"C:\Users\Administrator\Desktop\项目图片与音频\流水.jpg",
                    self.label_6: r"C:\Users\Administrator\Desktop\项目图片与音频\稻田.png"
                }
            },

            {
                "sounds": [  # 使用绝对路径
                    r"C:\Users\Administrator\Desktop\项目图片与音频\稻田里的水鸟和蛐蛐.mp3"
                ],
                "correct": [self.label_2, self.label_3, self.label_4],
                "images": {
                    self.label: r"C:\Users\Administrator\Desktop\项目图片与音频\乌龟.png",
                    self.label_2: r"C:\Users\Administrator\Desktop\项目图片与音频\蛐蛐.png",
                    self.label_3: r"C:\Users\Administrator\Desktop\项目图片与音频\稻田鸟.png",
                    self.label_4: r"C:\Users\Administrator\Desktop\项目图片与音频\稻谷.png",
                    self.label_6: r"C:\Users\Administrator\Desktop\项目图片与音频\稻田.png"
                }
            },

            {
                "sounds": [  # 使用绝对路径
                    r"C:\Users\Administrator\Desktop\项目图片与音频\对话.mp3"
                ],
                "correct": [self.label],
                "images": {
                    self.label: r"C:\Users\Administrator\Desktop\项目图片与音频\A.png",
                    self.label_2: r"C:\Users\Administrator\Desktop\项目图片与音频\B.png",
                    self.label_3: r"C:\Users\Administrator\Desktop\项目图片与音频\C.png",
                    self.label_4: r"C:\Users\Administrator\Desktop\项目图片与音频\D.png",
                    self.label_6: r"C:\Users\Administrator\Desktop\项目图片与音频\E.png"
                }
            },

            {
                "sounds": [  # 使用绝对路径
                    r"C:\Users\Administrator\Desktop\项目图片与音频\与皇帝交流.mp3"
                ],
                "correct": [self.label_2, self.label_3, self.label_4, self.label_6],
                "images": {
                    self.label: r"C:\Users\Administrator\Desktop\项目图片与音频\香蕉.png",
                    self.label_2: r"C:\Users\Administrator\Desktop\项目图片与音频\菠萝.png",
                    self.label_3: r"C:\Users\Administrator\Desktop\项目图片与音频\葡萄.png",
                    self.label_4: r"C:\Users\Administrator\Desktop\项目图片与音频\西瓜.png",
                    self.label_6: r"C:\Users\Administrator\Desktop\项目图片与音频\哈密瓜.png"
                }
            },

        ]
        self.current_question = 0
        self.media_players = []

        # 连接正确的信号
        self.submit_btn.clicked.connect(self.check_answer)

        for label in [self.label, self.label_2, self.label_3, self.label_4, self.label_6]:
            label.mousePressEvent = lambda event, l=label: self.toggle_selection(l)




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


def toggle_selection(self, label):
    """切换选择状态"""
    if label in self.selected_labels:
        self.selected_labels.remove(label)
        label.setStyleSheet("")
    else:
        self.selected_labels.append(label)
        label.setStyleSheet("border: 2px dashed blue;")


def preload_resources(self):
    """预加载资源（修正版）"""
    for question in self.question_bank:
        # 预加载音频（保持静音）
        sound = question["sounds"][0]  # 只取第一个声音文件
        player = QMediaPlayer()
        audio_output = QAudioOutput()
        audio_output.setVolume(0.0)  # 静音预加载
        player.setAudioOutput(audio_output)
        player.setSource(QUrl.fromLocalFile(sound))
        self.media_players.append(player)


def start_new_question(self):
    """开始新题目"""
    try:
        # 清除旧状态
        self.selected_labels = []
        for label in self.question_bank[self.current_question]["images"].keys():
            label.setStyleSheet("")

        # 获取当前题目数据
        question_data = self.question_bank[self.current_question]

        # 更新图片
        for label, image_path in question_data["images"].items():
            label.setPixmap(QtGui.QPixmap(image_path))

        # 随机排列位置
        labels = list(question_data["images"].keys())
        positions = [(20, 320), (170, 320), (340, 320), (510, 320), (670, 320)]
        random.shuffle(positions)
        for label, pos in zip(labels, positions):
            label.move(pos[0], pos[1])

        # 播放声音
        sound_file = question_data["sounds"][0]  # 只取第一个声音文件
        self.play_sound(sound_file)

    except Exception as e:
        self.show_error(f"题目加载失败: {str(e)}")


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


def check_answer(self):
    """验证答案"""
    try:
        question_data = self.question_bank[self.current_question]
        correct_labels = question_data["correct"]

        # 分类选择结果
        correct_selected = []
        wrong_selected = []
        for label in self.selected_labels:
            if label in correct_labels:
                correct_selected.append(label)
            else:
                wrong_selected.append(label)

        # 找出漏选的正确答案
        missing_correct = [l for l in correct_labels if l not in self.selected_labels]

        # 应用边框样式
        for label in correct_selected:
            label.setStyleSheet("border: 3px solid green;")
        for label in wrong_selected:
            label.setStyleSheet("border: 3px solid red;")
        for label in missing_correct:
            label.setStyleSheet("border: 3px solid yellow;")

        # 更新得分
        self.correct_count += len(correct_selected)
        self.total_questions += 1
        self.update_score()

        # 播放反馈
        is_correct = len(wrong_selected) == 0 and len(missing_correct) == 0
        self.play_feedback_sound(is_correct)

        # 2秒后切换题目
        QTimer.singleShot(2000, self.next_question)

    except Exception as e:
        self.show_error(f"验证失败: {str(e)}")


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
    self.score_label.setText(score_text)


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
    sound_file = self.question_bank[self.current_question]["sounds"][0]  # 只取第一个声音文件
    self.play_sound(sound_file)
    for label in [self.label, self.label_2, self.label_3, self.label_4, self.label_6]:
        label.setStyleSheet("")



class GUi(QtWidgets.QMainWindow, G_Ui):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

class HUi(QtWidgets.QMainWindow, H_Ui):
    def __init__(self):
        super().__init__()
        self.setupUi(self)


class IUi(QtWidgets.QMainWindow, I_Ui):
    def __init__(self):
        super().__init__()
        self.setupUi(self)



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