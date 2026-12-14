"""Canvas to display the vector drawing."""

#
#  (C) Copyright 2019, 2020, 2026  Pavel Tisnovsky
#
#  All rights reserved. This program and the accompanying materials
#  are made available under the terms of the Eclipse Public License v1.0
#  which accompanies this distribution, and is available at
#  http://www.eclipse.org/legal/epl-v10.html
#
#  Contributors:
#      Pavel Tisnovsky
#

import tkinter


class Canvas(tkinter.Canvas):
    """Canvas to display fractals."""

    def __init__(self, parent, width, height, main_window):
        """
        Initialize canvas.

        Create a Canvas configured for fractal display within the given Tkinter parent.

        Parameters:
                parent: The Tkinter parent widget that will contain this canvas.
                width (int): Width of the canvas in pixels.
                height (int): Height of the canvas in pixels.
                main_window: Reference to the main application window or
                             controller using this canvas.
        """
        super().__init__(parent, width=width, height=height, background="white")
        # self.draw_grid(width, height, Canvas.GRID_SIZE)
        # self.draw_boundary(width, height)
        self.width = width
        self.height = height
        self.main_window = main_window
