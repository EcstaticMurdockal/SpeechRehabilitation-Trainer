import sys
import os
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QLabel
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtCore import QUrl, pyqtSignal


class SentencePlayer(QWidget):
    playback_finished = pyqtSignal()  # 自定义播放完成信号

    def __init__(self):
        super().__init__()
        self.init_ui()
        self.init_player()
        self.load_audio_files()

    def init_ui(self):
        """初始化界面"""
        self.setWindowTitle("逐句播放器")
        self.setGeometry(300, 300, 400, 200)

        # 创建控件
        self.btn_play = QPushButton("播放下一句", self)
        self.lbl_status = QLabel("准备就绪", self)
        self.lbl_counter = QLabel("0/0", self)

        # 设置布局
        layout = QVBoxLayout()
        layout.addWidget(self.btn_play)
        layout.addWidget(self.lbl_status)
        layout.addWidget(self.lbl_counter)
        self.setLayout(layout)

        # 连接信号
        self.btn_play.clicked.connect(self.play_next)
        self.playback_finished.connect(self.on_playback_finished)

    def init_player(self):
        """初始化播放器"""
        self.player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.player.setAudioOutput(self.audio_output)
        self.player.playbackStateChanged.connect(self.handle_state_changed)

    def load_audio_files(self):
        """加载音频文件（示例路径，请根据实际情况修改）"""
        self.sentences = [
            "D:\QtDesginer声音与图片\audiosentence1_1_1.WAV",
            "D:\QtDesginer声音与图片\audiosentence2_1.WAV",
            "D:\QtDesginer声音与图片\audiosentence3_1.WAV",
            "D:\QtDesginer声音与图片\audiosentence4_1.WAV",
            "D:\QtDesginer声音与图片\audiosentence5_1.WAV"
        ]
        self.current_index = 0
        self.update_counter()

        # 检查文件是否存在
        for path in self.sentences:
            if not os.path.exists(path):
                self.show_error(f"文件不存在: {path}")
                return

    def play_next(self):
        """播放下一句"""
        if self.current_index >= len(self.sentences):
            self.current_index = 0  # 循环播放

        if self.player.playbackState() == QMediaPlayer.PlaybackState.PlayingState:
            self.player.stop()

        audio_path = self.sentences[self.current_index]
        self.player.setSource(QUrl.fromLocalFile(audio_path))
        self.player.play()
        self.lbl_status.setText(f"正在播放: {os.path.basename(audio_path)}")
        self.current_index += 1

    def handle_state_changed(self, state):
        """处理播放状态变化"""
        if state == QMediaPlayer.PlaybackState.StoppedState:
            self.playback_finished.emit()

    def on_playback_finished(self):
        """播放完成处理"""
        self.update_counter()
        if self.current_index >= len(self.sentences):
            self.lbl_status.setText("全部播放完成")
            self.current_index = 0
        else:
            self.lbl_status.setText("准备下一句")

    def update_counter(self):
        """更新计数器"""
        self.lbl_counter.setText(f"{min(self.current_index, len(self.sentences))}/{len(self.sentences)}")

    def show_error(self, message):
        """显示错误信息"""
        self.lbl_status.setText(f"错误: {message}")
        self.btn_play.setEnabled(False)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # 检查音频目录
    if not os.path.exists("audio"):
        os.makedirs("audio")
        print("请将音频文件放入audio目录，命名为sentence1.wav, sentence2.wav等")

    player = SentencePlayer()
    player.show()
    sys.exit(app.exec())