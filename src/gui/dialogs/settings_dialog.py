"""Implementation of application settings dialog."""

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


class SettingsDialog(tkinter.Toplevel):
    """Implementation of application settings dialog."""

    def __init__(self, parent: tkinter.Tk) -> None:
        """Initialize the dialog.

        Parameters:
            - parent: The parent widget for this dialog (typically a tkinter
              root or window).
        """
        tkinter.Toplevel.__init__(self, parent)
        self.title("Settings")

        # don't display the dialog in list of opened windows
        self.transient(parent)

        self.group1 = tkinter.LabelFrame(
            self,
            text="Renderer",
            padx=5,
            pady=8,
        )
        self.group2 = tkinter.LabelFrame(
            self,
            text="User interface",
            padx=5,
            pady=8,
        )
        self.group3 = tkinter.LabelFrame(
            self,
            text="Directories",
            padx=5,
            pady=8,
        )

        # frame group #1
        label = tkinter.Label(self.group1, text="Test")
        label.grid(row=1, column=1, sticky="W", padx=5, pady=5)

        self.group1.grid(row=1, column=1, sticky="WE")

        # frame group #2
        label = tkinter.Label(self.group2, text="Test")
        label.grid(row=1, column=1, sticky="W", padx=5, pady=5)

        self.group2.grid(row=2, column=1, sticky="WE")

        # frame group #3
        self.group3.grid(row=3, column=1, sticky="WE")
        label = tkinter.Label(self.group3, text="Test")
        label.grid(row=1, column=1, sticky="W", padx=5, pady=5)

        # rest
        ok_button = tkinter.Button(self, text="OK", command=self.ok)
        ok_button.grid(row=4, column=1, sticky="W")

        # close the dialog on 'x' click
        self.protocol("WM_DELETE_WINDOW", self.destroy)

        # get the focus
        self.grab_set()

        # how the buttons should behave
        self.bind("<Return>", lambda _: self.ok())
        self.bind("<Escape>", lambda _: self.destroy())

        # get the focus
        ok_button.focus_set()

    def ok(self) -> None:
        """Handle Ok button press."""
        self.destroy()


def settings_dialog(parent):
    """
    Open the "Settings" dialog.
    """
    SettingsDialog(parent)
