"""This module contains tests for the `clean_pycache` management command."""
import tempfile
from pathlib import Path
from unittest import mock


def create_temp_pycache() -> tuple["tempfile.TemporaryDirectory", "Path"]:
    """Create a temporary directory with a nested __pycache__ directory and a dummy .pyc file.

    Returns:
        A tuple containing the TemporaryDirectory and the full path to the __pycache__ directory.
    """
    tmpdir = tempfile.TemporaryDirectory()
    pycache_path = Path(tmpdir.name) / "some_module" / "__pycache__"
    pycache_path.mkdir(parents=True)
    (pycache_path / "dummy.pyc").touch()
    return tmpdir, pycache_path


def test_handle_removes_pycache_dir(mock_clean_pycache_command) -> None:
    """Test that __pycache__ directories are detected and deleted by the command."""
    tmpdir, pycache_path = create_temp_pycache()
    assert pycache_path.exists()

    with mock.patch("os.getcwd", return_value=tmpdir.name):
        mock_clean_pycache_command.handle()

    assert not pycache_path.exists()
    tmpdir.cleanup()


def test_handle_skips_when_no_pycache_dir(mock_clean_pycache_command) -> None:
    """Test that command runs without error when no __pycache__ exists."""
    with tempfile.TemporaryDirectory() as tmpdir:
        with mock.patch("os.getcwd", return_value=tmpdir):
            mock_clean_pycache_command.handle()


def test_delete_dirs_skips_invalid_paths(mock_clean_pycache_command) -> None:
    """Test that deletion handles invalid paths gracefully and does not raise exceptions."""
    fake_path = "/invalid/path/__pycache__"
    with mock.patch("shutil.rmtree", side_effect=OSError("Permission denied")):
        deleted = mock_clean_pycache_command._delete_dirs([fake_path])
        assert deleted == 0
