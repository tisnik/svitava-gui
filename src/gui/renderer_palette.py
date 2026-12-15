"""Palette displayed on the left side of renderer window."""

#
#  (C) Copyright 2017, 2018, 2026  Pavel Tisnovsky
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


class RendererPalette(tkinter.LabelFrame):
    """Palette displayed on the left side of main window."""

    def __init__(self, parent) -> None:
        """Initialize the palette."""
        super().__init__(parent, text="Renderer", padx=5, pady=5)
