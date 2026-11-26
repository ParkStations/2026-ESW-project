import tkinter as tk
import winsound
from PIL import Image, ImageTk

SCALE = 2                                    # PC 창에서만 확대해서 보기

KEY_MAP = {                                  # 키보드 대응표 (PC)
    "w": "up", "a": "left", "s": "down", "d": "right",
    "k": "A", "m": "B", "return": "start",
}

pressed = set()                              # 누르고 있는 중
just_pressed = set()                         # 이번 프레임에 새로 눌림

root = tk.Tk()
root.title("WANTED")
label = tk.Label(root)
label.pack()

SOUNDS = {"reload": "reload.wav", "cylinder": "cylinder.wav", "fire": "fire.wav", "dryfire": "dryfire.wav"}


def _on_key_press(event):
    key = KEY_MAP.get(event.keysym.lower())
    if key is None:
        return
    if key not in pressed:
        just_pressed.add(key)
    pressed.add(key)


def _on_key_release(event):
    key = KEY_MAP.get(event.keysym.lower())
    if key is not None:
        pressed.discard(key)


root.bind("<KeyPress>", _on_key_press)
root.bind("<KeyRelease>", _on_key_release)


def show(img):
    img = img.resize((img.width * SCALE, img.height * SCALE), Image.NEAREST)
    photo = ImageTk.PhotoImage(img)
    label.configure(image=photo)
    label.image = photo


def after(ms, func):
    root.after(ms, func)


def run():
    root.mainloop()


def close():
    root.destroy()

def play(name):
    path = "./assets/sounds/" + SOUNDS[name]
    winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)