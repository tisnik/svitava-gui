"""Fractals in complex plane dialog."""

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
from gui.dialogs.barnsley_fractal_type_dialog import BarnsleyFractalTypeDialog
from gui.dialogs.barnsley_julia_fractal_type_dialog import BarnsleyJuliaFractalTypeDialog
from gui.dialogs.julia_fractal_type_dialog import JuliaFractalTypeDialog
from gui.dialogs.mandelbrot_fractal_type_dialog import MandelbrotFractalTypeDialog


class ComplexFractalTypeDialog(tkinter.Toplevel):

    def __init__(self, parent: tkinter.Tk, icons: Icons) -> None:
        """
        Create a modal top-level dialog for selecting a fractal in the complex plane.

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
            self, text="Fractal in complex plane", padx=5, pady=5
        )
        top_part.grid(row=1, column=1, columnspan=2, sticky="NWSE")

        _mandelbrot_button, _mandelbrot_icons = image_button(
            top_part,
            "Mandelbrot variants",
            "cplx",
            "mandelbrot",
            0,
            1,
            self.on_mandelbrot_clicked,
        )
        _julia_button, _julia_icons = image_button(
            top_part,
            "Julia variants",
            "cplx",
            "julia",
            0,
            2,
            self.on_julia_clicked,
        )
        _barnsley_button, _barnsley_icons = image_button(
            top_part,
            "Barnsley variants",
            "cplx",
            "barnsley1",
            1,
            1,
            self.on_barnsley_clicked,
        )
        _barnsley_button, _barnsley_icons = image_button(
            top_part,
            "Barnsley Julia",
            "cplx",
            "barnsleyj",
            1,
            2,
            self.on_barnsley_julia_clicked,
        )
        _magnet1_button, _magnet1_icons = image_button(
            top_part,
            "Magnet variants",
            "cplx",
            "magnet1",
            2,
            1,
            self.on_magnet1_clicked,
        )
        _magnet2_button, _magnet2_icons = image_button(
            top_part,
            "Magnet Julia",
            "cplx",
            "magnet2",
            2,
            2,
            self.on_magnet2_clicked,
        )
        _lambda_button, _lambda_icons = image_button(
            top_part,
            "Lambda fractal variants",
            "cplx",
            "lambda",
            3,
            1,
            self.on_lambda_clicked,
        )
        _newton_button, _newton_icons = image_button(
            top_part,
            "Newton fractal",
            "cplx",
            "newton",
            3,
            2,
            self.on_newton_clicked,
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
        _mandelbrot_button.focus_set()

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

    def on_mandelbrot_clicked(self) -> None:
        MandelbrotFractalTypeDialog(self, self.icons)

    def on_julia_clicked(self) -> None:
        JuliaFractalTypeDialog(self, self.icons)

    def on_barnsley_clicked(self) -> None:
        BarnsleyFractalTypeDialog(self, self.icons)

    def on_barnsley_julia_clicked(self) -> None:
        BarnsleyJuliaFractalTypeDialog(self, self.icons)

    def on_magnet1_clicked(self) -> None:
        pass

    def on_magnet2_clicked(self) -> None:
        pass

    def on_lambda_clicked(self) -> None:
        pass

    def on_newton_clicked(self) -> None:
        pass
