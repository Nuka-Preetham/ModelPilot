import pytest

from modelpilot.analyzer import analyze_project


def test_project_analysis(tmp_path):
    (tmp_path / "app.py").write_text(
        "print('Hello ML')"
    )

    (tmp_path / "requirements.txt").write_text(
        "tensorflow==2.18.0\n"
        "torch==2.5.0\n"
        "numpy==2.1.0"
    )

    result = analyze_project(tmp_path)

    assert result["project_name"] == tmp_path.name
    assert result["total_files"] == 2
    assert result["python_files"] == 1
    assert result["requirements_found"] is True
    assert "tensorflow" in result["frameworks"]
    assert "pytorch" in result["frameworks"]


def test_invalid_project_path(tmp_path):
    invalid_path = tmp_path / "does_not_exist"

    with pytest.raises(ValueError):
        analyze_project(invalid_path)


def test_dockerfile_detection(tmp_path):
    (tmp_path / "Dockerfile").write_text(
        "FROM python:3.13"
    )

    result = analyze_project(tmp_path)

    assert result["dockerfile_exists"] is True


def test_no_requirements_file(tmp_path):
    (tmp_path / "app.py").write_text(
        "print('Hello')"
    )

    result = analyze_project(tmp_path)

    assert result["requirements_found"] is False
    assert result["frameworks"] == []