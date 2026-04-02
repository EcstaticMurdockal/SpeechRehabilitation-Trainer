import sys
import random
import os

from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtCore import QUrl, QTimer
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput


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
        self.label.setGeometry(QtCore.QRect(60, 300, 121, 111))
        self.label.setText("")
        self.label.setPixmap(QtGui.QPixmap("D:/QtDesginer声音与图片/飞机.jpg"))
        self.label.setScaledContents(True)
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(parent=Form)
        self.label_2.setGeometry(QtCore.QRect(230, 300, 121, 111))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap("D:/QtDesginer声音与图片/火车.jpg"))
        self.label_2.setScaledContents(True)
        self.label_2.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(parent=Form)
        self.label_3.setGeometry(QtCore.QRect(400, 300, 121, 111))
        self.label_3.setText("")
        self.label_3.setPixmap(QtGui.QPixmap("D:/QtDesginer声音与图片/汽车.jpg"))
        self.label_3.setScaledContents(True)
        self.label_3.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(parent=Form)
        self.label_4.setGeometry(QtCore.QRect(570, 300, 121, 111))
        self.label_4.setText("")
        self.label_4.setPixmap(QtGui.QPixmap("D:/QtDesginer声音与图片/轮船.jpg"))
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

        self.Form = Form  # 保存Form引用
        self.current_answer = None
        self.score = 0
        self.total_questions = 0
        self.correct_count = 0

        # 初始化计分标签
        self.score_label = QtWidgets.QLabel(parent=Form)
        self.score_label.setGeometry(QtCore.QRect(20, 500, 300, 30))
        self.score_label.setObjectName("score_label")

        # 初始化媒体播放器
        self.media_player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.media_player.setAudioOutput(self.audio_output)

        # 连接信号
        self.pushButton_4 = QtWidgets.QPushButton(parent=Form)
        self.pushButton_4.setGeometry(QtCore.QRect(500, 500, 91, 41))
        font = QtGui.QFont()
        font.setPointSize(18)
        self.pushButton_4.setFont(font)
        self.pushButton_4.setObjectName("pushButton_4")

        # 连接信号（确保在控件创建之后）
        self.pushButton_4.clicked.connect(self.try_again)
        self.pushButton_3.clicked.connect(self.start_new_question)
        for label in [self.label, self.label_2, self.label_3, self.label_4]:
            label.mousePressEvent = lambda event, l=label: self.check_answer(l)

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "听声辨图小游戏"))
        self.pushButton.setText(_translate("Form", "听声辨图"))
        self.pushButton_2.setText(_translate("Form", "返回"))
        self.label_5.setText(_translate("Form",
                                        "<html><head/><body><p><span style=\" font-size:18pt;\">请听声音并选择对应的图片</span></p></body></html>"))
        self.pushButton_3.setText(_translate("Form", "开始测试"))
        self.pushButton_4.setText(_translate("Form", "再玩一次"))
        self.score_label.setText(_translate("Form", "分数: 0 | 进度: 0/5 | 正确: 0"))
        self.score_label.setGeometry(QtCore.QRect(300, 460, 300, 31))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.score_label.setFont(font)

    def start_new_question(self):
        """开始新题目"""
        try:
            if self.total_questions >= 5:
                QtWidgets.QMessageBox.information(self.Form, "完成", "测试完成！")
                return

            # 随机打乱图片位置
            labels = [self.label, self.label_2, self.label_3, self.label_4]
            x_positions = [80, 250, 420, 590]
            random.shuffle(x_positions)

            for label, x in zip(labels, x_positions):
                label.move(x, 280)
                label.setStyleSheet("")  # 清除边框

            # 设置正确答案
            self.current_answer = random.choice(labels)
            self.play_sound()

            self.total_questions += 1
            self.update_score()

        except Exception as e:
            self.show_error(f"初始化题目失败: {str(e)}")

    def play_sound(self):
        """播放对应声音"""
        try:
            sound_mapping = {
                self.label: "D:/QtDesginer声音与图片/飞机声音音效.mp3",
                self.label_2: "D:/QtDesginer声音与图片/火车.mp3",
                self.label_3: "D:/QtDesginer声音与图片/汽车声音音效.mp3",
                self.label_4: "D:/QtDesginer声音与图片/轮船.mp3"
            }
            file_path = sound_mapping.get(self.current_answer)

            if not os.path.exists(file_path):
                raise FileNotFoundError(f"音频文件缺失: {file_path}")

            self.media_player.setSource(QUrl.fromLocalFile(file_path))
            self.media_player.play()

        except Exception as e:
            self.show_error(f"播放声音失败: {str(e)}")

    def check_answer(self, selected_label):
        """验证用户选择"""
        try:
            if selected_label == self.current_answer:
                selected_label.setStyleSheet("border: 3px solid green;")
                self.play_feedback_sound(True)
                self.correct_count += 1
            else:
                selected_label.setStyleSheet("border: 3px solid red;")
                self.current_answer.setStyleSheet("border: 3px solid green;")
                self.play_feedback_sound(False)

            self.update_score()
            QTimer.singleShot(2000, self.start_new_question)

        except Exception as e:
            self.show_error(f"答案验证失败: {str(e)}")

    def play_feedback_sound(self, is_correct):
        """播放反馈声音"""
        sound_file = "回答正确.mp3" if is_correct else "回答错误.mp3"
        if os.path.exists(sound_file):
            self.media_player.setSource(QUrl.fromLocalFile(sound_file))
            self.media_player.play()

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
        """重置游戏"""
        self.total_questions = 0
        self.correct_count = 0
        self.update_score()
        self.start_new_question()


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_Form()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec())