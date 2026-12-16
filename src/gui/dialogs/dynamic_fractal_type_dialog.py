"""Dynamic system (fractal) type dialog."""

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


class DynamicFractalTypeDialog(tkinter.Toplevel):

    def __init__(self, parent: tkinter.Tk, icons: Icons) -> None:
        """
        Initialize the DynamicFractalTypeDialog as a Toplevel window attached to the given parent.

        Initializes the Toplevel window as a child of `parent`, builds the
        dialog's labeled frame and a Cancel button, binds the window close
        button and Escape key to close the dialog, and grabs focus to make the
        dialog modal.

        Parameters:
            - parent: The parent Tk or widget to which this dialog window will
              be attached.
        """
        tkinter.Toplevel.__init__(self, parent)
        top_part = tkinter.LabelFrame(self, text="Dynamic system", padx=5, pady=5)
        top_part.grid(row=1, column=1, sticky="NWSE")

        _lorenz_button, _lorenz_icons = image_button(
            top_part,
            "Lorenz",
            "dynamic",
            "lorenz",
            0,
            1,
            self.on_lorenz_clicked,
        )

        # rest
        cancelButton = tkinter.Button(
            self,
            text="Cancel",
            width=100,
            image=icons.exit_icon,
            compound=tkinter.LEFT,
            command=self.cancel,
        )
        cancelButton.grid(row=2, column=1, sticky="NWSE")

        helpButton = tkinter.Button(
            self,
            text="Help",
            width=100,
            image=icons.help_faq_icon,
            compound=tkinter.LEFT,
            command=self.help,
        )
        helpButton.grid(row=2, column=2, sticky="NWSE")

        # how the buttons should behave
        self.bind("<Escape>", lambda _: self.destroy())

        # don't display the dialog in list of opened windows
        self.transient(parent)

        # close the dialog on 'x' click
        self.protocol("WM_DELETE_WINDOW", self.destroy)

        # get the focus
        self.grab_set()
        self.parent = parent
        _lorenz_button.focus()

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

    def on_lorenz_clicked(self) -> None:
        pass
