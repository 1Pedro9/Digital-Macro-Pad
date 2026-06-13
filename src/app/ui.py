import tkinter as tk
from tkinter import PhotoImage

from data.data import fetch_macros

_EMOJI_FONT = None

def _get_emoji_bitmap(emoji_char):
    global _EMOJI_FONT
    from fontTools.ttLib import TTFont

    if _EMOJI_FONT is None:
        _EMOJI_FONT = TTFont(
            "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
        )
    cmap = _EMOJI_FONT.getBestCmap()
    glyph_id = cmap[ord(emoji_char)]
    return _EMOJI_FONT["CBDT"].strikeData[0][glyph_id]


def render_emoji_image(emoji_char, size=(64, 64)):
    from PIL import Image, ImageTk
    import io

    try:
        bitmap = _get_emoji_bitmap(emoji_char)
        png_start = bitmap.data.find(b"\x89PNG")
        if png_start < 0:
            return None
        img = Image.open(io.BytesIO(bitmap.data[png_start:]))
        img = img.resize(size, Image.LANCZOS)
        if img.mode != "RGBA":
            img = img.convert("RGBA")
        return ImageTk.PhotoImage(img)
    except Exception:
        return None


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
            img = PhotoImage(file=path)
            button = tk.Button(frame, image=img)
            button.image_ref = img
        elif macro[2] == 2:
            img = render_emoji_image(macro[3])
            if img:
                button = tk.Button(frame, image=img)
                button.image_ref = img
            else:
                button = tk.Button(frame, text=macro[3])
        else:
            button = tk.Button(frame, text=macro[3])

        button.pack(pady=10)
        buttons.append(button)

    frame.buttons = buttons

        

