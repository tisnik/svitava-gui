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

import icons.application_exit as application_exit
import icons.configure as configure
import icons.draw_arrow_forward as draw_arrow_forward
import icons.edit as edit
import icons.menu as menu
import icons.file_open as file_open
import icons.file_save as file_save
import icons.file_save_as as file_save_as
import icons.fill_color as fill_color
import icons.filter_new as filter_new
import icons.fractal_new as fractal_new
import icons.help_about as help_about
import icons.help_faq as help_faq
import icons.pattern as pattern


class Icons:
    """All icons used on the GUI."""

    def __init__(self):
        """Initialize all icons and convert them to PhotoImage."""
        self.exit_icon = tkinter.PhotoImage(data=application_exit.icon)
        self.help_faq_icon = tkinter.PhotoImage(data=help_faq.icon)
        self.help_about_icon = tkinter.PhotoImage(data=help_about.icon)

        self.fractal_new_icon = tkinter.PhotoImage(data=fractal_new.icon)
        self.filter_new_icon = tkinter.PhotoImage(data=filter_new.icon)
        self.fill_color_icon = tkinter.PhotoImage(data=fill_color.icon)
        self.pattern_new_icon = tkinter.PhotoImage(data=pattern.icon)

        self.draw_arrow_forward_icon = tkinter.PhotoImage(
            data=draw_arrow_forward.icon
        )

        self.file_open_icon = tkinter.PhotoImage(data=file_open.icon)
        self.file_save_icon = tkinter.PhotoImage(data=file_save.icon)
        self.file_save_as_icon = tkinter.PhotoImage(data=file_save_as.icon)

        self.edit_icon = tkinter.PhotoImage(data=edit.icon)
        self.menu_icon = tkinter.PhotoImage(data=menu.icon)
        self.configure_icon = tkinter.PhotoImage(data=configure.icon)
