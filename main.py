from tkinter import messagebox

from pytube.cli import on_progress
from pytubefix import YouTube
from tkinter import *
from tkvideo import tkvideo

FONT = ("Courier New", 18, "italic")
def download_video():
    try:
        url = input.get()
        yt = YouTube(url, on_progress_callback=on_progress)
        ys = yt.streams.get_highest_resolution()
        ys.download() #you can add output_path to choose folder to save them in
        messagebox.showinfo("Download Complete", "Yayy!! Have fun")
    except Exception as e:
        messagebox.showerror("Error", f"Couldnt download sorry!")


def download_audio():
    try:
        url = input.get()
        yt = YouTube(url, on_progress_callback=on_progress)
        ys = yt.streams.get_audio_only()
        ys.download() #you can add output_path to choose folder to save them in
        messagebox.showinfo("Download Complete", "Yayy!! Have fun")
    except Exception as e:
        messagebox.showerror("Error", f"Couldnt download sorry!")



# ----- UI

window = Tk()
window.title("YouTube Downloader")
window.config(bg="#FCF5EE")
window.config(padx = 40, pady = 20)

header1 = Label(window, text="──────────୨ৎ──────────", font=("Courier New", 18, "normal"), bg="#FCF5EE", fg="#EE6983")
header1.grid(row=0, column=0, columnspan=2)
message = Label(window, text="Place your url here:", font=FONT, bg="#FCF5EE", fg="#850E35")
message.grid(column=0, row=1, columnspan=2)


input = Entry(width=50, )
input.grid(column=0, row=2, columnspan=2, pady=10)
input.focus()

listen = Label()
listen.grid(column=0, row=3, padx=10)
videoListen = tkvideo("media\cat-music.mp4", listen, loop=1, size=(150,150))
videoListen.play()

watch = Label()
watch.grid(column=1, row=3, padx=10)
videoWatch = tkvideo("media\cat-blink.gif", watch, loop=1, size=(150,150))
videoWatch.play()

button = Button(text="Download audio", command=download_audio, background="#FFC4C4")
button.grid(column=0, row=4,pady=10)

button = Button(text="Download video", command=download_video, background="#FFC4C4")
button.grid(column=1, row=4,pady=10)

header2 = Label(window, text="──────────୨ৎ──────────", font=("Courier New", 18, "normal"), bg="#FCF5EE", fg="#EE6983")
header2.grid(column=0, row=5, columnspan=2)

window.mainloop()