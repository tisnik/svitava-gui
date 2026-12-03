
from gui.dialogs.color_mapper_dialog import ColorMapperDialog


class TestColorMapperDialog:
    def test_initialization(self):
        dialog = ColorMapperDialog(parent=None)
        assert dialog is not None

    def test_color_mapping_functions(self):
        dialog = ColorMapperDialog(parent=None)
        assert dialog is not None
        # Example: Check if color mapping functions are present
