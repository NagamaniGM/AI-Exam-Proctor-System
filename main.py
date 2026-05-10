import subprocess
import sys
from tkinter import *

window = Tk()

# Window settings
window.title("AI Exam Proctor System")

window.geometry("750x550")

window.configure(bg="#1e1e2f")

# App icon
window.iconbitmap("assets/icon.ico")

# Title
title = Label(
    window,
    text="AI-Based Smart Exam Proctoring System",
    font=("Arial", 24, "bold"),
    bg="#1e1e2f",
    fg="white"
)

title.pack(pady=25)

# Subtitle
subtitle = Label(
    window,
    text="Real-Time Suspicious Activity Detection Using AI",
    font=("Arial", 14),
    bg="#1e1e2f",
    fg="#cccccc"
)

subtitle.pack(pady=5)

# Status label
status_label = Label(
    window,
    text="System Ready",
    font=("Arial", 14, "bold"),
    bg="#1e1e2f",
    fg="#00ff99"
)

status_label.pack(pady=20)

# Features heading
feature_title = Label(
    window,
    text="System Features",
    font=("Arial", 16, "bold"),
    bg="#1e1e2f",
    fg="white"
)

feature_title.pack(pady=10)

# Features list
features = Label(
    window,
    text=
    "• Real-Time Face Detection\n"
    "• Multiple Person Detection\n"
    "• Screenshot Evidence Capture\n"
    "• SQLite Database Logging\n"
    "• AI-Based Monitoring\n"
    "• Smart Warning System",
    font=("Arial", 13),
    justify=LEFT,
    bg="#1e1e2f",
    fg="#dddddd"
)

features.pack(pady=10)

# Start monitoring function
def start_monitoring():

    status_label.config(
        text="Monitoring Started...",
        fg="yellow"
    )

    subprocess.run([sys.executable, "detector.py"])

# Start button
start_button = Button(
    window,
    text="START AI MONITORING",
    font=("Arial", 16, "bold"),
    bg="#00b894",
    fg="white",
    padx=20,
    pady=12,
    borderwidth=0,
    command=start_monitoring
)

start_button.pack(pady=35)

# Footer
footer = Label(
    window,
    text="Developed Using Python + OpenCV + SQLite + Tkinter",
    font=("Arial", 10),
    bg="#1e1e2f",
    fg="#aaaaaa"
)

footer.pack(side=BOTTOM, pady=20)

# Run window
window.mainloop()