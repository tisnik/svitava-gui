"""Barnsley fractal type dialog."""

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

from gui.icons import Icons
from gui.common.image_button import image_button
from gui.dialogs.renderer_dialog import RendererDialog


class BarnsleyFractalTypeDialog(tkinter.Toplevel):

    def __init__(self, parent: tkinter.Tk, icons: Icons) -> None:
        """
        Create a modal top-level dialog for selecting a Barnsley fractal in the complex plane.

        Initializes the Toplevel window as a child of `parent`, builds the
        dialog's labeled frame and a Cancel button, binds the window close
        button and Escape key to close the dialog, and grabs focus to make the
        dialog modal.

        Parameters:
            - parent (tkinter.Widget): Parent widget or window that owns this
              dialog.
        """
        tkinter.Toplevel.__init__(self, parent)
        top_part = tkinter.LabelFrame(
            self, text="Barnsley fractal variants", padx=5, pady=5
        )
        top_part.grid(row=1, column=1, columnspan=2, sticky="NWSE")

        _barnsley_button, _barnsley_icons = image_button(
            top_part,
            "Classic Barnsley fractal",
            "cplx",
            "barnsley1",
            0,
            2,
            self.on_barnsley_clicked,
        )

        # rest
        cancel_button = tkinter.Button(
            self,
            text="Cancel",
            width=100,
            image=icons.exit_icon,
            compound=tkinter.LEFT,
            command=self.cancel,
        )
        cancel_button.grid(row=2, column=1, sticky="NWSE")

        help_button = tkinter.Button(
            self,
            text="Help",
            width=100,
            image=icons.help_faq_icon,
            compound=tkinter.LEFT,
            command=self.help,
        )
        help_button.grid(row=2, column=2, sticky="NWSE")

        # how the buttons should behave
        self.bind("<Escape>", lambda _: self.destroy())

        # don't display the dialog in list of opened windows
        self.transient(parent)

        # close the dialog on 'x' click
        self.protocol("WM_DELETE_WINDOW", self.destroy)

        # save the icons
        self.icons = icons

        # get the focus
        self.grab_set()
        self.parent = parent
        _barnsley_button.focus_set()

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

    def on_barnsley_clicked(self) -> None:
        RendererDialog(self, self.icons)
