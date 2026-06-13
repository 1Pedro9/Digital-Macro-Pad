import tkinter as tk
from tkinter import PhotoImage

from data.data import fetch_macros

frame = None
conn = None
def init_ui(_frame, _conn):
    global frame, conn
    frame = _frame
    conn = _conn

    render_apps()

def render_apps():
    macros = fetch_macros(conn)
    buttons = []
    
    for macro in macros:
        button = None

        if macro[2] == 1:
            path = f"assets/images/{macro[3]}"
            print(path)
            img = PhotoImage(file=path)
            button = tk.Button(frame, image=img)
            # CRITICAL: Store on the button AND reference it through the button
            button.image_ref = img  # Use a unique attribute name
        else:
            button = tk.Button(frame, text=macro[3])
        
        button.pack(pady=10)
        buttons.append(button)
    
    # Keep buttons referenced
    frame.buttons = buttons

        

