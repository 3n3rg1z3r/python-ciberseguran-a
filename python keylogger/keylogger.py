from pynput import keyboard

IGNORAR = {
    keyboard.Key.shift,
    keyboard.Key.shift_r,
    keyboard.Key.ctrl_l,
    keyboard.Key.ctrl_r,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.caps_lock,
    keyboard.Key.cmd,
}


def on_press(key):
    if key == keyboard.Key.esc:
        print("\nEncerrando...")
        return False

    if key in IGNORAR:
        return None

    try:
        print(key.char, end="", flush=True)
    except AttributeError:
        if key == keyboard.Key.enter:
            print()
        elif key == keyboard.Key.tab:
            print("[TAB]", end="", flush=True)
        elif key == keyboard.Key.space:
            print(" ", end="", flush=True)
        else:
            print(f"[{key.name}]", end="", flush=True)


with keyboard.Listener(on_press=on_press) as listener:
    listener.join()