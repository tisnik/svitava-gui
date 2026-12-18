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

import tkinter

from gui.canvas import Canvas
from gui.icons import Icons
from gui.renderer_palette import RendererPalette
from gui.status_bar import StatusBar


class RendererDialog(tkinter.Toplevel):
    def __init__(self, parent, _: Icons):
        """
        Create a fractal renderer dialog.

        Parameters:
            - parent (tkinter.Tk or tkinter.Toplevel): The parent window to
              which the dialog is transient; may be None.
        """
        tkinter.Toplevel.__init__(self, parent)
        # TODO: change title
        self.title("Help")
        self.transient(parent)

        #self.geometry("800x600")

        self.canvas = Canvas(self, 600, 400, self)

        # TODO: add widgets onto palette
        self.palette = RendererPalette(self)
        self.statusbar = StatusBar(self)

        self.configure_grid()

        self.palette.grid(column=1, row=1, sticky="NWSE")
        self.canvas.grid(column=2, row=1, sticky="NWSE")
        self.statusbar.grid(column=1, row=2, columnspan=2, sticky="WE")

        # how the buttons should behave
        self.bind("<Escape>", lambda _: self.destroy())

        # don't display the dialog in list of opened windows
        self.transient(parent)

        # close the dialog on 'x' click
        self.protocol("WM_DELETE_WINDOW", self.destroy)

        # get the focus
        self.grab_set()
        self.parent = parent

    def configure_grid(self) -> None:
        """Configure grid on canvas."""
        tkinter.Grid.rowconfigure(self, 1, weight=1)
        tkinter.Grid.rowconfigure(self, 2, weight=0)
        tkinter.Grid.columnconfigure(self, 2, weight=1)

    def cancel(self) -> None:
        """
        Close the dialog window.

        Destroys the Toplevel window, closing the dialog and releasing its associated resources.
        """
        self.destroy()

    def help(self):
        pass

    def show(self) -> None:
        """
        Display the dialog (restore if minimized) and block until the window is closed.

        This brings the dialog to the foreground if it was minimized and then
        waits for the dialog window to be destroyed, preventing code execution
        from continuing until the user closes the dialog.
        """
        self.wm_deiconify()
        self.wait_window()
