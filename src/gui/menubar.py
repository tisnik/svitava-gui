"""Menu bar displayed on the main window."""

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

from configuration import Configuration
from gui.dialogs.about_dialog import about
from gui.dialogs.color_mapper_dialog import select_color_mapper_dialog
from gui.dialogs.filter_type_dialog import select_filter_type_dialog
from gui.dialogs.fractal_type_dialog import select_fractal_type_dialog
from gui.dialogs.help_dialog import help
from gui.dialogs.pattern_type_dialog import select_pattern_type_dialog
from gui.dialogs.settings_dialog import settings_dialog


class Menubar(tkinter.Menu):
    """Create the application's menubar and its dropdown menus."""

    def __init__(self, parent, main_window, icons, configuration: Configuration):
        """
        Create and populate the application's top-level menu bar and bind its keyboard shortcuts.

        Parameters:
            - parent (tkinter.Tk or tkinter.Widget): The root or parent
              widget to attach the menu to and register key bindings on.
            - main_window (object): Application main window providing
              resources used by the menus (for example `icons`) and
              callbacks.
        """
        super().__init__(parent, tearoff=False)

        self.parent = parent
        self.icons = icons
        self.main_window = main_window

        self.main_menu_font = ("", configuration.main_menu_font_size)
        self.menu_font = ("", configuration.menu_font_size)

        self.file_menu = self._build_file_menu()
        self.renderer_menu = self._build_renderer_menu()
        self.processor_menu = self._build_processor_menu()
        self.compositor_menu = self._build_compositor_menu()
        self.palette_menu = self._build_palette_menu()
        self.settings_menu = self._build_settings_menu()

        self.help_menu = tkinter.Menu(self, tearoff=0, font=self.menu_font)
        self.help_menu.add_command(
            label="Help",
            image=icons.help_faq_icon,
            compound="left",
            underline=0,
            accelerator="F1",
            command=help,
        )
        self.help_menu.add_separator()
        self.help_menu.add_command(
            label="About",
            image=icons.help_about_icon,
            accelerator="F11",
            compound="left",
            underline=0,
            command=about,
        )

        self.add_cascade(
            label="File", menu=self.file_menu, underline=0, font=self.main_menu_font
        )
        self.add_cascade(
            label="Renderer", menu=self.renderer_menu, underline=0, font=self.main_menu_font
        )
        self.add_cascade(
            label="Processor",
            menu=self.processor_menu,
            underline=0,
            font=self.main_menu_font,
        )
        self.add_cascade(
            label="Compositor",
            menu=self.compositor_menu,
            underline=0,
            font=self.main_menu_font,
        )
        self.add_cascade(
            label="Palette", menu=self.palette_menu, underline=1, font=self.main_menu_font
        )
        self.add_cascade(
            label="Settings", menu=self.settings_menu, underline=0, font=self.main_menu_font
        )
        self.add_cascade(
            label="Help", menu=self.help_menu, underline=0, font=self.main_menu_font
        )

        self.parent.bind("<F1>", lambda event: help())
        self.parent.bind("<F11>", lambda event: about())
        self.parent.bind(
            "<Control-n>", lambda event: self.command_fractal_type_dialog()
        )

    def _build_file_menu(self):
        """Create and return the File dropdown menu."""
        menu = tkinter.Menu(self, tearoff=False, font=self.menu_font)
        menu.add_command(
            label="Load project",
            image=self.icons.file_open_icon,
            compound="left",
            underline=0,
            accelerator="Ctrl+L",
            command=self.command_load_project,
        )
        menu.add_command(
            label="Save project",
            image=self.icons.file_save_icon,
            compound="left",
            underline=0,
            accelerator="Ctrl+S",
            command=self.command_save_project,
        )
        menu.add_separator()
        menu.add_command(
            label="Quit",
            image=self.icons.exit_icon,
            compound="left",
            underline=0,
            accelerator="Ctrl+Q",
            command=self.parent.quit,
        )
        return menu

    def _build_renderer_menu(self):
        """Create and return the Renderer dropdown, including its submenus."""
        menu = tkinter.Menu(self, tearoff=False, font=self.menu_font)
        menu.add_command(
            label="New fractal dialog",
            image=self.icons.fractal_new_icon,
            compound="left",
            underline=0,
            accelerator="Ctrl+N",
            command=self.command_fractal_type_dialog,
        )
        menu.add_command(
            label="New pattern dialog",
            image=self.icons.pattern_new_icon,
            compound="left",
            underline=4,
            accelerator="Ctrl+P",
            command=self.command_pattern_type_dialog,
        )
        menu.add_separator()
        menu.add_cascade(
            label="Fractal selection",
            image=self.icons.menu_icon,
            compound="left",
            underline=0,
            menu=self._build_fractal_selection_submenu(menu),
        )
        menu.add_cascade(
            label="Pattern selection",
            image=self.icons.menu_icon,
            compound="left",
            underline=8,
            menu=self._build_pattern_selection_submenu(menu),
        )
        return menu

    def _build_fractal_selection_submenu(self, parent_menu):
        """Create and return a fractal selection submenu.

        Args:
            parent_menu: Menu that will own the returned submenu.
        """
        submenu = tkinter.Menu(parent_menu, tearoff=False, font=self.menu_font)
        submenu.add_command(
            label="Project A",
            command=lambda: print("Project A"),
        )
        submenu.add_command(
            label="Project B",
            command=lambda: print("Project B"),
        )
        return submenu

    def _build_pattern_selection_submenu(self, parent_menu):
        """Create and return a pattern selection submenu.

        Args:
            parent_menu: Menu that will own the returned submenu.
        """
        submenu = tkinter.Menu(parent_menu, tearoff=False, font=self.menu_font)
        submenu.add_command(
            label="Project A",
            command=lambda: print("Project A"),
        )
        submenu.add_command(
            label="Project B",
            command=lambda: print("Project B"),
        )
        return submenu

    def _build_processor_menu(self):
        """Create and return the Processor dropdown menu."""
        menu = tkinter.Menu(self, tearoff=False, font=self.menu_font)
        menu.add_command(
            label="New filter",
            image=self.icons.filter_new_icon,
            compound="left",
            underline=4,
            accelerator="Ctrl+F",
            command=self.command_filter_type_dialog,
        )
        menu.add_separator()
        menu.add_command(
            label="New color mapper",
            image=self.icons.fill_color_icon,
            compound="left",
            underline=4,
            accelerator="Ctrl+C",
            command=self.command_color_mapper_dialog,
        )
        return menu

    def _build_compositor_menu(self):
        """Create and return the Compositor dropdown menu."""
        menu = tkinter.Menu(self, tearoff=False, font=self.menu_font)
        menu.add_command(
            label="New connection",
            image=self.icons.draw_arrow_forward_icon,
            compound="left",
            underline=4,
            accelerator="Ctrl+A",
            command=self.command_new_connection,
        )
        return menu

    def _build_palette_menu(self):
        """Create and return the Palette dropdown menu."""
        menu = tkinter.Menu(self, tearoff=False, font=self.menu_font)
        menu.add_command(
            label="Load palette",
            image=self.icons.file_open_icon,
            compound="left",
            underline=0,
            command=self.command_load_palette,
        )
        menu.add_command(
            label="Save palette",
            image=self.icons.file_save_icon,
            compound="left",
            underline=0,
            command=self.command_save_palette,
        )
        menu.add_separator()
        menu.add_command(
            label="Palette editor",
            image=self.icons.edit_icon,
            compound="left",
            underline=0,
            command=self.command_palette_editor,
        )
        return menu

    def _build_settings_menu(self):
        """Create and return the Settings dropdown menu."""
        menu = tkinter.Menu(self, tearoff=False, font=self.menu_font)
        menu.add_command(
            label="Configuration",
            image=self.icons.configure_icon,
            compound="left",
            underline=0,
            accelerator="F9",
            command=self.settings_dialog,
        )
        return menu

    def command_load_project(self):
        """Load project from selected file into workspace."""
        # TODO: missing implementation
        pass

    def command_save_project(self):
        """Save project into selected file."""
        # TODO: missing implementation
        pass

    def command_fractal_type_dialog(self):
        """
        Open the fractal-type selection dialog.

        Displays the dialog that lets the user choose a fractal type to create.
        """
        select_fractal_type_dialog(self.parent, self.icons)

    def command_pattern_type_dialog(self):
        """
        Open the pattern selection dialog.

        Displays the dialog that lets the user choose a pattern type to create.
        """
        select_pattern_type_dialog(self.parent, self.icons)

    def command_filter_type_dialog(self):
        """
        Open the filter selection dialog.

        Displays the dialog that lets the user choose a filter type to create.
        """
        select_filter_type_dialog(self.parent)

    def command_color_mapper_dialog(self):
        """
        Open the color mapper selection dialog.

        Displays the dialog that lets the user choose a color mapper to create.
        """
        select_color_mapper_dialog(self.parent)

    def settings_dialog(self):
        """
        Open the settings dialog.

        Displays the dialog with configuration/settings.
        """
        settings_dialog(self.parent)

    def command_new_connection(self):
        """
        Open new connection dialog.
        """

    def command_load_palette(self):
        """
        Open load palette dialog.
        """

    def command_save_palette(self):
        """
        Open save palette dialog.
        """

    def command_palette_editor(self):
        """
        Open the palette editor.
        """
