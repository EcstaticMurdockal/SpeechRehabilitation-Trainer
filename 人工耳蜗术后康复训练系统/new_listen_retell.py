import tkinter as tk
from tkinter import messagebox
import pyaudio
import wave
import random
from aip import AipSpeech
import os

# 百度智能云配置（请替换为您的实际凭证）
APP_ID = '30882068 '
API_KEY = 'afKDxuj1diwk8VDDWiMXUzVV'
SECRET_KEY = 'yuPixQ5heK26PQX0nWMGXLDYAPEAXXRM'

# 初始化百度语音客户端
client = AipSpeech(APP_ID, API_KEY, SECRET_KEY)

# 中文词库
word_list = ["你好", "谢谢", "再见", "中国", "苹果"]

# 随机选择练习文本
practice_text = random.choice(word_list)

# 录制音频
def record_audio(filename="user_recording.wav", duration=3):
    CHUNK = 1024
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    RATE = 16000  # 百度ASR要求16000Hz
    RECORD_SECONDS = duration

    p = pyaudio.PyAudio()
    stream = p.open(format=FORMAT, channels=CHANNELS, rate=RATE, input=True, frames_per_buffer=CHUNK)
    frames = []

    print("开始录音...")
    for _ in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
        data = stream.read(CHUNK)
        frames.append(data)
    print("录音结束。")

    stream.stop_stream()
    stream.close()
    p.terminate()

    wf = wave.open(filename, 'wb')
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(p.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b''.join(frames))
    wf.close()

# 生成并播放标准发音
def generate_and_play_standard():
    global practice_text
    practice_text = random.choice(word_list)  # 重新随机选择练习文本
    result = client.synthesis(practice_text, 'zh', 1, {'vol': 5, 'per': 4})
    if not isinstance(result, dict):
        with open('standard.mp3', 'wb') as f:
            f.write(result)
        os.system('standard.mp3')  # 播放音频（Windows下使用os.system）
    else:
        print("生成失败:", result)

# 语音识别
def recognize_speech(filename="user_recording.wav"):
    with open(filename, 'rb') as fp:
        audio_data = fp.read()
    result = client.asr(audio_data, 'wav', 16000, {'dev_pid': 1537})  # 1537为普通话
    if result['err_no'] == 0:
        return result['result'][0]
    else:
        return "无法识别音频"

# 评分与反馈
def calculate_score(original, recognized):
    if original == recognized:
        return 100, "发音正确！"
    else:
        # 简单相似度计算
        similarity = sum(a == b for a, b in zip(original, recognized)) / len(original)
        score = int(similarity * 100)
        suggestion = "发音有误，建议重听标准发音并注意声调。"
        return score, suggestion

# GUI应用程序
class PronunciationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("听音复述软件")
        self.root.geometry("400x300")

        # 提示标签
        self.label = tk.Label(root, text=f"请点击'播放标准发音'并模仿", font=("Arial", 12))
        self.label.pack(pady=10)

        # 播放标准发音按钮
        self.play_button = tk.Button(root, text="播放标准发音", command=generate_and_play_standard, font=("Arial", 10))
        self.play_button.pack(pady=5)

        # 录制按钮
        self.record_button = tk.Button(root, text="录制发音", command=self.record_and_analyze, font=("Arial", 10))
        self.record_button.pack(pady=5)

        # 反馈文本框
        self.feedback_text = tk.Text(root, height=5, width=50)
        self.feedback_text.pack(pady=10)

    def record_and_analyze(self):
        record_audio()  # 录制音频
        recognized_text = recognize_speech()  # 识别音频
        score, suggestion = calculate_score(practice_text, recognized_text)
        feedback = f"原音：{practice_text}\n用户发音：{recognized_text}\n评分：{score} 分\n建议：{suggestion}"
        self.feedback_text.delete(1.0, tk.END)
        self.feedback_text.insert(tk.END, feedback)
    def record_and_analyze(self):
        try:
            self.record_audio()
            recognized = self.recognize_speech()
            score, suggestion = self.calculate_score(recognized)
            feedback = (f"原音：{self.practice_text}\n用户发音：{recognized}"
                        f"\n评分：{score} 分\n建议：{suggestion}")
            self.feedback_text.setPlainText(feedback)
        except Exception as e:
            QMessageBox.critical(self, '错误', f'出现异常: {str(e)}')

# 主程序
if __name__ == "__main__":
    root = tk.Tk()
    app = PronunciationApp(root)
    root.mainloop()

# 清理临时文件
def cleanup():
    if os.path.exists("user_recording.wav"):
        os.remove("user_recording.wav")
    if os.path.exists("standard.mp3"):
        os.remove("standard.mp3")

import atexit
atexit.register(cleanup)