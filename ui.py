import sys
import os
from PySide6.QtWidgets import QApplication, QWidget,QPushButton,QLabel,QVBoxLayout,QVBoxLayout, QHBoxLayout,QSlider,QListWidget
from PySide6.QtCore import Qt,QUrl
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput


app = QApplication(sys.argv)
window = QWidget()
window.resize(400,300)
label = QLabel("未播放", window)
label.setStyleSheet("font-size:18px;")

#横向排列，播放栏
prev_btn = QPushButton("上一首")
play_btn = QPushButton("播放")
next_btn = QPushButton("下一首")
button_layout = QHBoxLayout()
button_layout.addWidget(prev_btn)
button_layout.addWidget(play_btn)
button_layout.addWidget(next_btn)

#函数变量
playing = False



#相应函数
def update_label(value):
    seconds = value // 1000
    minutes = seconds // 60
    seconds = seconds % 60
    music_label.setText(f"{minutes:02}:{seconds:02}")

#滑动条
music_label=QLabel("0")
slider = QSlider(Qt.Horizontal)
slider.setRange(0, 0)
#slider.setMinimum(0)
#slider.setMaximum(100)#进度条最大时间，之后改成歌曲时长
slider.valueChanged.connect(update_label)
music_slider= QHBoxLayout()
music_slider.addWidget(slider)
music_slider.addWidget(music_label)

#
def update_duration(duration):
    slider.setRange(0, duration)

def update_position(position):
    if not is_dragging:
        slider.setValue(position)


#播放器
player = QMediaPlayer()#播放器
audio_output = QAudioOutput()#音频输出
player.setAudioOutput(audio_output)#连接扬声器
audio_output.setVolume(0.5)#设置声音
music_path = "D:/music/极光奏鸣曲.mp3"
player.setSource(QUrl.fromLocalFile(music_path))

#进度条
player.durationChanged.connect(update_duration)
player.positionChanged.connect(update_position)

#拖动进度条
is_dragging = False
def slider_pressed():
    global is_dragging
    is_dragging = True
def slider_released():
    global is_dragging
    is_dragging = False
    player.setPosition(slider.value())
slider.sliderPressed.connect(slider_pressed)
slider.sliderReleased.connect(slider_released)

#临时歌曲列表
playlist = [
    "D:/music/极光奏鸣曲.mp3",
    "D:/music/星降之海.mp3"
]
current_index = 0
def load_music(index):
    global current_index
    current_index = index

    url = QUrl.fromLocalFile(playlist[index])
    player.setSource(url)
    player.play()
    global playing
    label.setText("正在播放")
    play_btn.setText("暂停")
    playing=True
def play_next():
    next_index = (current_index + 1) % len(playlist)
    load_music(next_index)
def play_prev():
    next_index = (current_index - 1) % len(playlist)
    load_music(next_index)
def check_next(status):
    if status == QMediaPlayer.EndOfMedia:
        play_next()
player.mediaStatusChanged.connect(check_next)

#歌曲列表
list_widget = QListWidget()
for music in playlist:
    name = os.path.basename(music)
    list_widget.addItem(name)
def play_selected_music(item):
    index = list_widget.row(item)
    load_music(index)
list_widget.itemClicked.connect(play_selected_music)

#按钮函数
def control(action):
    global playing
    if action == "prev":
        label.setText("正在播放")
        playing=True
        play_prev()
    elif action == "play":
        if playing:
            label.setText("未播放")
            play_btn.setText("播放")
            playing=False
            player.pause()
        else:
            label.setText("正在播放")
            play_btn.setText("暂停")
            playing=True
            player.play()
    elif action == "next":
        label.setText("正在播放")
        playing=True
        play_next()
prev_btn.clicked.connect(lambda: control("prev"))
play_btn.clicked.connect(lambda: control("play"))
next_btn.clicked.connect(lambda: control("next"))



#纵向排列
main_layout = QVBoxLayout()
main_layout.addWidget(label)
main_layout.addWidget(list_widget)
main_layout.addLayout(music_slider)
main_layout.addLayout(button_layout)
window.setLayout(main_layout)

window.show()
sys.exit(app.exec())