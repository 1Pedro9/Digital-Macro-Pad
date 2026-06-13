import tkinter as tk

frame = None

def init_window(init_ui=None):
    global frame
    print("[INFO]: Tkinter window starting")
    
    frame = tk.Tk()
    frame.title("Macro Pad")
    frame.geometry("300x600")
    
    if init_ui is not None:
        init_ui(frame)

    frame.mainloop()


