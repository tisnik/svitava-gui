from pathlib import Path
import tkinter

_image_cache: dict[str, tkinter.PhotoImage] = {}

def get_image(master: tkinter.Misc, path: str) -> tkinter.PhotoImage:
    key = str(Path(path).resolve())

    if key not in _image_cache:
        _image_cache[key] = tkinter.PhotoImage(master=master, file=key)

    return _image_cache[key]
