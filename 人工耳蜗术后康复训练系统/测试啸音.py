import pyaudio
import sys

# 初始化 PyAudio 实例
p = pyaudio.PyAudio()
print(p.get_default_input_device_info())
# 打开麦克风
def open_mic():
    stream = p.open(
        format=pyaudio.paInt16,  # 必须明确指定音频格式‌:ml-citation{ref="1,3" data="citationList"}
        channels=1,
        rate=44100,
        input=True,
        frames_per_buffer=1024,
        # 可选补充设备索引参数‌:ml-citation{ref="5,6" data="citationList"}
        input_device_index=p.get_default_input_device_info()["index"]
    )
    return stream


# 关闭麦克风
def close_mic(stream):
    stream.stop_stream()
    stream.close()
    print("麦克风已关闭")

# 使用示例
if __name__ == "__main__":
    mic_stream = open_mic()
    input("按回车键关闭麦克风...")
    close_mic(mic_stream)
    p.terminate()  # 释放 PyAudio 资源
try:
    stream = p.open(...)
except Exception as e:
    print(f"初始化失败: {str(e)}")
    p.terminate()
    sys.exit(1)  # 异常退出‌:ml-citation{ref="1,3" data="citationList"}
