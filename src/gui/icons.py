"""All icons used on the GUI."""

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

import icons.application_exit
import icons.configure
import icons.draw_arrow_forward
import icons.edit
import icons.menu
import icons.file_open
import icons.file_save
import icons.file_save_as
import icons.fill_color
import icons.filter_new
import icons.fractal_new
import icons.help_about
import icons.help_faq
import icons.pattern


class Icons:
    """All icons used on the GUI."""

    def __init__(self):
        """Initialize all icons and convert them to PhotoImage."""
        self.exit_icon = tkinter.PhotoImage(data=icons.application_exit.icon)
        self.help_faq_icon = tkinter.PhotoImage(data=icons.help_faq.icon)
        self.help_about_icon = tkinter.PhotoImage(data=icons.help_about.icon)

        self.fractal_new_icon = tkinter.PhotoImage(data=icons.fractal_new.icon)
        self.filter_new_icon = tkinter.PhotoImage(data=icons.filter_new.icon)
        self.fill_color_icon = tkinter.PhotoImage(data=icons.fill_color.icon)
        self.pattern_new_icon = tkinter.PhotoImage(data=icons.pattern.icon)

        self.draw_arrow_forward_icon = tkinter.PhotoImage(
            data=icons.draw_arrow_forward.icon
        )

        self.file_open_icon = tkinter.PhotoImage(data=icons.file_open.icon)
        self.file_save_icon = tkinter.PhotoImage(data=icons.file_save.icon)
        self.file_save_as_icon = tkinter.PhotoImage(data=icons.file_save_as.icon)

        self.edit_icon = tkinter.PhotoImage(data=icons.edit.icon)
        self.menu_icon = tkinter.PhotoImage(data=icons.menu.icon)
        self.configure_icon = tkinter.PhotoImage(data=icons.configure.icon)
