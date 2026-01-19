import tkinter as tk
import subprocess
import threading
import random
import winsound
import time
import requests

# ================= CONFIG =================
PYTHON_PATH = r"C:\Program Files\Python313\python.exe"
AI_PATH = r"D:\AI_ASSISTANT\main.py"
ACCESS_CODE = "LEGACY"
MAX_ATTEMPTS = 3

KERNEL_LOGS = [
    "[    0.000000] Initializing cgroup subsys cpuset",
    "[    0.000000] Initializing cgroup subsys cpu",
    "[    0.012431] Linux version 6.1.0-darkcore",
    "[    0.045231] ACPI: Local APIC address 0xfee00000",
    "[    0.132984] PCI: Using configuration type 1",
    "[    0.248773] Kernel randomization enabled",
    "[    0.384921] Mounting /proc filesystem",
    "[    0.512443] Mounting /sys filesystem",
    "[    0.731992] Loading AI kernel modules",
    "[    1.028442] Neural driver initialized",
    "[    1.329944] Voice subsystem online",
    "[    1.621993] Memory allocator ready",
    "[    1.903442] System integrity verified",
]

# ================= ROOT =================
root = tk.Tk()
root.attributes("-fullscreen", True)
root.configure(bg="black")
root.overrideredirect(True)

# ================= STATE =================
attempts = 0

# ================= UI =================
logo = tk.Label(
    root, text="", fg="#00ff9c", bg="black",
    font=("Consolas", 36, "bold")
)
logo.pack(pady=50)

log_box = tk.Text(
    root, bg="black", fg="#00ff9c",
    font=("Consolas", 14), bd=0, height=12
)
log_box.pack(expand=True)

ascii_panel = tk.Label(
    root, text="", fg="#00ff9c", bg="black",
    font=("Consolas", 10), justify="left", anchor="nw"
)
ascii_panel.place(relx=0.67, rely=0.1, relwidth=0.32, relheight=0.8)

start_btn = tk.Button(
    root,
    text="▶ BEGIN BOOT SEQUENCE",
    fg="#00ff9c",
    bg="black",
    font=("Consolas", 18),
    bd=0
)
start_btn.pack(pady=30)

# ================= UTILS =================
def beep(freq=1200, dur=120):
    winsound.Beep(freq, dur)

def screen_shake():
    for _ in range(6):
        x = random.randint(-8, 8)
        y = random.randint(-8, 8)
        root.geometry(f"+{x}+{y}")
        root.update()
        time.sleep(0.03)
    root.geometry("+0+0")

# ================= ASCII =================
def ascii_knot():
    try:
        with requests.get("https://ascii.live/knot", stream=True, timeout=10) as r:
            buf = ""
            for line in r.iter_lines(decode_unicode=True):
                if not line:
                    continue
                buf += line + "\n"
                if buf.count("\n") > 30:
                    buf = buf.split("\n", 1)[1]
                ascii_panel.config(text=buf)
    except:
        ascii_panel.config(text="ASCII FEED OFFLINE")

# ================= BOOT =================
def typing_effect(text, i=0):
    if not logo.winfo_exists():
        return
    if i <= len(text):
        logo.config(text=text[:i] + "_")
        root.after(80, typing_effect, text, i + 1)
    else:
        logo.config(text=text)

def kernel_boot(i=0):
    if i < len(KERNEL_LOGS):
        log_box.insert(tk.END, KERNEL_LOGS[i] + "\n")
        log_box.see(tk.END)
        beep()
        root.after(90, kernel_boot, i + 1)
    else:
        root.after(600, launch_ai)

def launch_ai():
    log_box.insert(tk.END, "\nAI CORE ONLINE\n")
    log_box.see(tk.END)
    subprocess.Popen(
        [PYTHON_PATH, AI_PATH],
        creationflags=subprocess.CREATE_NEW_CONSOLE
    )
    root.after(800, root.destroy)

# ================= PASSWORD =================
def ask_password():
    global attempts

    # clear screen
    for w in root.winfo_children():
        w.destroy()

    label = tk.Label(
        root, text="ENTER ACCESS KEY",
        fg="#00ff9c", bg="black",
        font=("Consolas", 28, "bold")
    )
    label.pack(pady=40)

    entry = tk.Entry(
        root, fg="#00ff9c", bg="black",
        insertbackground="#00ff9c",
        font=("Consolas", 24),
        justify="center",
        show="*", bd=0
    )
    entry.pack(pady=20)
    entry.focus()

    status = tk.Label(
        root, text="", fg="red",
        bg="black", font=("Consolas", 14)
    )
    status.pack()

    def check(event=None):
        global attempts
        if entry.get() == ACCESS_CODE:
            beep()
            screen_shake()
            boot_sequence()
        else:
            attempts += 1
            winsound.Beep(400, 200)
            screen_shake()
            entry.delete(0, tk.END)
            status.config(text=f"ACCESS DENIED ({attempts}/{MAX_ATTEMPTS})")

            if attempts >= MAX_ATTEMPTS:
                status.config(text="SYSTEM LOCKED")
                root.after(2000, root.destroy)

    entry.bind("<Return>", check)

# ================= FLOW =================
def boot_sequence():
    # clear screen
    for w in root.winfo_children():
        w.destroy()

    # recreate UI
    global logo, log_box

    logo = tk.Label(
        root,
        text="",
        fg="#00ff9c",
        bg="black",
        font=("Consolas", 36, "bold")
    )
    logo.pack(pady=50)

    log_box = tk.Text(
        root,
        bg="black",
        fg="#00ff9c",
        font=("Consolas", 14),
        bd=0,
        height=12
    )
    log_box.pack(expand=True)

    typing_effect("A I  C O R E")
    root.after(1500, kernel_boot)


# ================= START =================
start_btn.config(command=ask_password)
threading.Thread(target=ascii_knot, daemon=True).start()
root.mainloop()
