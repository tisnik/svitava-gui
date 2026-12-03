"""Unit tests for the version set in version.py."""

from semver import Version

from version import __version__


def test_version_is_set():
    """Check if the project version is set."""
    assert __version__ is not None


def test_version_is_semantic_version():
    """Check if the version is proper semantic version."""
    Version.parse(__version__)
