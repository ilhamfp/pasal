"""Tests for deterministic OCR correction patterns."""

from parser.ocr_correct import correct_ocr_errors


def test_double_periods_are_collapsed():
    text = "Setiap orang wajib mematuhi ketentuan.."

    assert correct_ocr_errors(text) == "Setiap orang wajib mematuhi ketentuan."


def test_double_periods_after_list_markers_are_collapsed():
    text = "i.. melakukan pengawasan;\na.. menyusun standar;"

    assert correct_ocr_errors(text) == "i. melakukan pengawasan;\na. menyusun standar;"


def test_ellipsis_is_preserved():
    text = "Ketentuan ini berlaku..."

    assert correct_ocr_errors(text) == "Ketentuan ini berlaku..."
