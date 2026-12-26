from pathlib import Path

import pytest

from automation_toolkit.organizer.file_organizer import (
    get_category,
    organize_folder,
)


def test_image_category():
    assert get_category(Path("photo.JPG")) == "Images"


def test_unknown_file_category():
    assert get_category(Path("notes.xyz")) == "Others"


def test_dry_run_does_not_move_files(tmp_path):
    file = tmp_path / "photo.jpg"
    file.write_text("test image")

    result = organize_folder(tmp_path)

    assert result["dry_run"] is True
    assert len(result["organized"]) == 1
    assert file.exists()
    assert not (tmp_path / "Images").exists()


def test_organize_moves_files(tmp_path):
    file = tmp_path / "report.pdf"
    file.write_text("test document")

    result = organize_folder(tmp_path, dry_run=False)

    assert len(result["organized"]) == 1
    assert (tmp_path / "Documents" / "report.pdf").exists()
    assert not file.exists()


def test_duplicate_filename_is_not_overwritten(tmp_path):
    image_folder = tmp_path / "Images"
    image_folder.mkdir()
    (image_folder / "photo.jpg").write_text("existing image")

    file = tmp_path / "photo.jpg"
    file.write_text("new image")

    organize_folder(tmp_path, dry_run=False)

    assert (image_folder / "photo.jpg").read_text() == "existing image"
    assert (image_folder / "photo_1.jpg").read_text() == "new image"


def test_missing_folder_raises_error(tmp_path):
    missing = tmp_path / "missing"

    with pytest.raises(FileNotFoundError):
        organize_folder(missing)


def test_file_path_raises_error(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("test")

    with pytest.raises(NotADirectoryError):
        organize_folder(file)


def test_subdirectory_is_recorded_as_skipped(tmp_path):
    subfolder = tmp_path / "ExistingFolder"
    subfolder.mkdir()

    result = organize_folder(tmp_path)

    assert str(subfolder) in result["skipped"]
