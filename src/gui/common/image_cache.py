"""Load and cache Tkinter images by their resolved file path."""

#
#  (C) Copyright 2019, 2026  Pavel Tisnovsky
#
#  All rights reserved. This program and the accompanying materials
#  are made available under the terms of the Eclipse Public License v1.0
#  which accompanies this distribution, and is available at
#  http://www.eclipse.org/legal/epl-v10.html
#
#  Contributors:
#      Pavel Tisnovsky
#

from pathlib import Path
import tkinter


_image_cache: dict[str, tkinter.PhotoImage] = {}


def get_image(master: tkinter.Misc, path: str) -> tkinter.PhotoImage:
    """Return a cached image, loading it from disk if necessary.

    The path is resolved to an absolute path before it is used as the cache
    key. If an image has already been loaded from that path, the cached
    ``PhotoImage`` is returned.

    Args:
        master: Tkinter widget or interpreter that owns the image.
        path: Path to the image file.

    Returns:
        The loaded or cached ``PhotoImage``.
    """
    key = str(Path(path).resolve())

    if key not in _image_cache:
        _image_cache[key] = tkinter.PhotoImage(master=master, file=key)

    return _image_cache[key]
