import tkinter as tk
import random

window = tk.Tk()
window.title("Aim Trainer")

frame = tk.Frame(window, width=625, height=625)
frame.pack()


window.resizable(True, True)

window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window.geometry(f"{window_width}x{window_height}+{(screen_width - window_width) // 2}+{(screen_height - window_height) // 2}")

window.mainloop()