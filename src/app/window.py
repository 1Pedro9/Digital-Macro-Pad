import tkinter as tk


def init_window():
    print("[INFO]: Tkinter window starting")
    
    frame = tk.Tk()
    frame.title("Macro Pad")
    frame.geometry("300x600")
    return frame

def start_window(frame):
    frame.mainloop()


