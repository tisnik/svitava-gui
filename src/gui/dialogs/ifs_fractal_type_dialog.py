"""Dialog to select IFS fractal."""

#
#  (C) Copyright 2026  Pavel Tisnovsky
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

class IFSFractalTypeDialog(tkinter.Toplevel):

    def __init__(self, parent: tkinter.Tk, icons: Icons) -> None:
        """
        Create the IFSFractalTypeDialog as a tkinter Toplevel window attached to the given parent.

        Parameters:
            - parent (tkinter.Widget): The parent/master widget or window to
              which this dialog will be attached.
        """
        tkinter.Toplevel.__init__(self, parent)
        top_part = tkinter.LabelFrame(
            self, text="IFS", padx=5, pady=5
        )
        top_part.grid(row=1, column=1, columnspan=2, sticky="NWSE")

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

        # get the focus
        self.grab_set()
        self.parent = parent
        cancel_button.focus_set()

    def cancel(self):
        """
        Close the dialog window.

        Destroys the Toplevel window, closing the dialog and releasing its associated resources.
        """
        self.destroy()

    def help(self):
        pass

    def show(self):
        """
        Display the dialog (restore if minimized) and block until the window is closed.

        This brings the dialog to the foreground if it was minimized and then
        waits for the dialog window to be destroyed, preventing code execution
        from continuing until the user closes the dialog.
        """
        self.wm_deiconify()
        self.wait_window()
