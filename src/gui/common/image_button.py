"""Helpers for creating image-based Tkinter buttons."""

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

from collections.abc import Callable

import tkinter


def image_button(
    placement: tkinter.Widget,
    text: str,
    prefix: str,
    icon_name: str,
    row: int,
    column: int,
    command: Callable,
) -> tuple[tkinter.Widget, tuple[tkinter.PhotoImage, tkinter.PhotoImage]]:
    """
    Create and place a framed button for starting an action with hoverable icons.

    Parameters:
        - placement: The parent tkinter widget or container where the
          button will be placed.
        - text (str): Label displayed below the icon on the button.
        - prefix (str): Image prefix
        - icon_name (str): Base name of the icon files located in the
          images/ directory (without suffix).
        - row (int): Grid row index where the button will be placed.
        - column (int): Grid column index where the button will be placed.
        - command (callable): Callback invoked when the button is clicked.

    Returns:
        - tuple: (button, icons) where `button` is the created
          tkinter.Button and `icons` is a two-tuple (color_photoimage,
          bw_photoimage) of tkinter.PhotoImage objects used for hover and
          default states.
    """
    icons = (
        tkinter.PhotoImage(file=f"images/{prefix}/{icon_name}.png"),
        tkinter.PhotoImage(file=f"images/{prefix}/{icon_name}_bw.png"),
    )

    button = tkinter.Button(placement, command=command)
    button.config(text=text, image=icons[1], compound=tkinter.TOP)
    button.grid(row=row, column=column)

    button.bind("<Enter>", lambda _: button.config(image=icons[0]))
    button.bind("<Leave>", lambda _: button.config(image=icons[1]))

    return button, icons
