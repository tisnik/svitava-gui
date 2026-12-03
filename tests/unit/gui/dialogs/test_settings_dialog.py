
from gui.dialogs.settings_dialog import SettingsDialog


class TestSettingsDialog:
    def test_initialization(self):
        dialog = SettingsDialog(parent=None)
        assert dialog is not None
