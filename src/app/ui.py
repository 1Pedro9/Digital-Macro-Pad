import tkinter as tk
from tkinter import PhotoImage

frame = None
def init_ui(_frame):
    global frame
    frame = _frame

    render_apps()

def render_apps():
    
    img = PhotoImage(file="assets/images/app1.png")

    button = tk.Button(frame, image=img, command= lambda: print("hello baby giiiirl"))
    button.image = img
    button.pack(pady=10);
    



