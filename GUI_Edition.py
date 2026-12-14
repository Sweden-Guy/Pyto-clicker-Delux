import tkinter as tk
import keyboard
import pyautogui

root = tk.Tk()
root.title("Autoclicker")
root.configure(background="white")
root.minsize(250, 200)
root.maxsize(500, 500)
root.geometry("300x200+50+50")

pyautogui.PAUSE = 0
pyautogui.FAILSAFE = True

running = False
f6_was_pressed = False
click_job = None

def get_cps():
    try:
        cps = float(cps_entry.get())
        if cps <= 0:
            raise ValueError
        return cps
    except ValueError:
        status_label.config(text="Enter a number above 0")
        return None

def click_loop():
    global click_job

    if not running:
        click_job = None
        return

    pyautogui.click()
    cps = get_cps()

    if cps is None:
        set_running(False)
        return

    click_job = root.after(int(1000 / cps), click_loop)

def set_running(value):
    global running, click_job

    cps = get_cps()
    if value and cps is None:
        return

    running = value

    if running:
        status_label.config(text=f"Running - {cps:g} CPS")
        toggle_button.config(text="Stop")
        click_loop()
    else:
        status_label.config(text="Stopped")
        toggle_button.config(text="Start")
        if click_job is not None:
            root.after_cancel(click_job)
            click_job = None

def toggle_running():
    set_running(not running)

def poll_f6():
    global f6_was_pressed

    f6_pressed = keyboard.is_pressed("f6")
    if f6_pressed and not f6_was_pressed:
        toggle_running()
    f6_was_pressed = f6_pressed

    root.after(50, poll_f6)

tk.Label(root, text="Autoclicker").pack(pady=(10, 5))
tk.Label(root, text="Start/Stop whith F6").pack(pady=(10, 5))

tk.Label(root, text="Clicks per second:").pack()
cps_entry = tk.Entry(root, justify="center")
cps_entry.insert(0, "10")
cps_entry.pack(padx=20, pady=5)

status_label = tk.Label(root, text="Stopped")
status_label.pack(pady=5)

toggle_button = tk.Button(root, text="Start", command=toggle_running)
toggle_button.pack(pady=5)

root.after(50, poll_f6)
root.mainloop()
