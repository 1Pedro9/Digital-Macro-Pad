from app.window import init_window, start_window
from app.ui import init_ui
from data.data import init_connection, fetch_macros

frame =     None
conn =      None

def main():
    print("[INFO]: Starting System")
    
    conn = init_connection()
    frame = init_window()

    init_ui(frame, conn)
    
    start_window(frame)
