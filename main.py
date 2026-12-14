import os
import sys
import subprocess
import ctypes
import tkinter as tk
from tkinter import filedialog, messagebox

APP_TITLE = "It's My PC : an app by Hiroshi Kelner"

BG = "#282828"
PANEL = "#333333"
TEXT = "#FFFFFF"
MUTED = "#A0A0A0"
BORDER = "#404040"


def is_running_as_admin():
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def restart_as_admin():
    if is_running_as_admin():
        return

    if getattr(sys, "frozen", False):
        executable = sys.executable
        parameters = subprocess.list2cmdline(sys.argv[1:])
    else:
        executable = sys.executable
        parameters = subprocess.list2cmdline([os.path.abspath(sys.argv[0]), *sys.argv[1:]])

    result = ctypes.windll.shell32.ShellExecuteW(
        None,
        "runas",
        executable,
        parameters,
        None,
        1
    )

    if result <= 32:
        ctypes.windll.user32.MessageBoxW(
            None,
            "Administrator access is required to run this app.",
            APP_TITLE,
            0x10
        )

    sys.exit(0)


restart_as_admin()


def resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


def enable_dark_titlebar(window):
    try:
        window.update()

        hwnd = ctypes.windll.user32.GetParent(window.winfo_id())

        DWMWA_USE_IMMERSIVE_DARK_MODE = 20
        value = ctypes.c_int(1)

        ctypes.windll.dwmapi.DwmSetWindowAttribute(
            hwnd,
            DWMWA_USE_IMMERSIVE_DARK_MODE,
            ctypes.byref(value),
            ctypes.sizeof(value)
        )
    except:
        pass


def browse_folder():
    folder = filedialog.askdirectory()
    if folder:
        path_var.set(folder)


def run_command(cmd):
    try:
        subprocess.run(cmd, shell=True, check=False)
    except Exception as e:
        messagebox.showerror("Error", str(e))


def apply_changes():
    folder = path_var.get().strip()

    if not folder:
        messagebox.showwarning(
            "No Folder",
            "Please select a folder first."
        )
        return

    if not os.path.exists(folder):
        messagebox.showerror(
            "Invalid Folder",
            "Folder does not exist."
        )
        return

    try:
        status_var.set("Working...")
        root.update()

        if remove_readonly_var.get():
            run_command(
                f'attrib -r "{folder}\\*" /s /d'
            )

        if take_ownership_var.get():
            run_command(
                f'takeown /f "{folder}" /r /d y'
            )

        if full_control_var.get():
            username = os.getlogin()

            run_command(
                f'icacls "{folder}" /grant "{username}":(OI)(CI)F /t /c'
            )

        if admin_control_var.get():
            run_command(
                f'icacls "{folder}" /grant Administrators:(OI)(CI)F /t /c'
            )

        status_var.set("Done")

        messagebox.showinfo(
            APP_TITLE,
            "Finished applying permissions."
        )

    except Exception as e:
        status_var.set("Error")
        messagebox.showerror("Error", str(e))


root = tk.Tk()
root.title(APP_TITLE)
root.geometry("700x600")
root.configure(bg=BG)
root.resizable(False, False)

icon_path = resource_path("icon.ico")
if os.path.exists(icon_path):
    try:
        root.iconbitmap(icon_path)
    except Exception:
        pass

enable_dark_titlebar(root)

path_var = tk.StringVar()
status_var = tk.StringVar(value="Ready")

remove_readonly_var = tk.BooleanVar(value=True)
take_ownership_var = tk.BooleanVar(value=True)
full_control_var = tk.BooleanVar(value=True)
admin_control_var = tk.BooleanVar(value=False)

button_style = {
    "bg": PANEL,
    "fg": TEXT,
    "activebackground": "#404040",
    "activeforeground": TEXT,
    "relief": "flat",
    "bd": 0,
    "font": ("Segoe UI", 10)
}

checkbox_style = {
    "bg": BG,
    "fg": TEXT,
    "activebackground": BG,
    "activeforeground": TEXT,
    "selectcolor": PANEL,
    "font": ("Segoe UI", 10),
    "highlightthickness": 0
}

# Header

tk.Label(
    root,
    text="It's My PC",
    font=("Segoe UI", 24, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w", padx=30, pady=(25, 5))

tk.Frame(
    root,
    bg=BORDER,
    height=1
).pack(fill="x", padx=25, pady=25)

# Folder Label

tk.Label(
    root,
    text="TARGET FOLDER",
    font=("Segoe UI", 10, "bold"),
    bg=BG,
    fg=MUTED
).pack(anchor="w", padx=30)

# Path Section

path_frame = tk.Frame(root, bg=BG)
path_frame.pack(fill="x", padx=30, pady=(10, 20))

path_entry = tk.Entry(
    path_frame,
    textvariable=path_var,
    bg=PANEL,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat",
    bd=0,
    font=("Segoe UI", 10)
)
path_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=12,
    padx=(0, 10)
)

browse_btn = tk.Button(
    path_frame,
    text="Browse",
    command=browse_folder,
    width=12,
    **button_style
)
browse_btn.pack(side="right", ipady=8)

# Actions Label

tk.Label(
    root,
    text="ACTIONS",
    font=("Segoe UI", 10, "bold"),
    bg=BG,
    fg=MUTED
).pack(anchor="w", padx=30)

# Options

options = tk.Frame(root, bg=BG)
options.pack(fill="x", padx=30, pady=(10, 20))

tk.Checkbutton(
    options,
    text="Remove Read-Only Attributes",
    variable=remove_readonly_var,
    **checkbox_style
).pack(anchor="w", pady=4)

tk.Checkbutton(
    options,
    text="Take Ownership",
    variable=take_ownership_var,
    **checkbox_style
).pack(anchor="w", pady=4)

tk.Checkbutton(
    options,
    text="Grant Full Control to Current User",
    variable=full_control_var,
    **checkbox_style
).pack(anchor="w", pady=4)

tk.Checkbutton(
    options,
    text="Grant Full Control to Administrators",
    variable=admin_control_var,
    **checkbox_style
).pack(anchor="w", pady=4)

tk.Label(
    root,
    text="Applies to all files and folders within the selected folder.",
    font=("Segoe UI", 10),
    bg=BG,
    fg=MUTED
).pack(anchor="w", padx=30)

# Bottom Spacer

tk.Frame(
    root,
    bg=BG
).pack(expand=True, fill="both")

# Apply Button

run_btn = tk.Button(
    root,
    text="Apply Changes",
    command=apply_changes,
    font=("Segoe UI", 11, "bold"),
    bg="#EAEAEA",
    fg="#222222",
    activebackground="#FFFFFF",
    activeforeground="#222222",
    relief="flat",
    bd=0
)
run_btn.pack(
    fill="x",
    padx=30,
    pady=(0, 20),
    ipady=12
)

# Status

status = tk.Label(
    root,
    textvariable=status_var,
    bg=BG,
    fg=MUTED,
    font=("Segoe UI", 10)
)
status.pack(anchor="w", padx=30, pady=(0, 20))

root.mainloop()
