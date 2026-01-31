import tkinter as tk
from tkinter import ttk

def get_user_preferences():
    preferences = {}

    def on_submit():
        preferences['language'] = lang_var.get()
        preferences['artist'] = artist_entry.get()
        root.destroy()

    root = tk.Tk()
    root.title("Music Preferences")
    root.geometry("300x250")

    tk.Label(root, text="Select Language:", font=("Arial", 10)).pack(pady=5)
    lang_var = tk.StringVar(value="English")
    lang_options = ["English", "Hindi", "Spanish", "Telugu", "Punjabi", "French"]
    lang_menu = ttk.Combobox(root, textvariable=lang_var, values=lang_options)
    lang_menu.pack(pady=5)

    tk.Label(root, text="Preferred Artist (Optional):", font=("Arial", 10)).pack(pady=5)
    artist_entry = tk.Entry(root)
    artist_entry.pack(pady=5)

    submit_btn = tk.Button(root, text="Start Detection", command=on_submit, bg="#4CAF50", fg="white")
    submit_btn.pack(pady=20)

    root.mainloop()
    return preferences