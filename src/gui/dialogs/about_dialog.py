"""Implementation of simple 'About' dialog."""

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


from tkinter import messagebox


def about() -> None:
    """Show 'about' dialog."""
    messagebox.showinfo(
        "About Svitava GUI",
        "GUI interface for the Svitava fractal renderer\n\n"
        "Author Pavel Tišnovský"
    )
