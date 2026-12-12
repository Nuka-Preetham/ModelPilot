
import pytest

from modelpilot.dockerfile_generator import generate_dockerfile


def test_generate_dockerfile(tmp_path):
    (tmp_path / "app.py").write_text(
        "print('Hello ML')"
    )

    (tmp_path / "requirements.txt").write_text(
        "numpy"
    )

    dockerfile = generate_dockerfile(tmp_path)

    assert dockerfile.exists()

    content = dockerfile.read_text()

    assert "FROM python:3.12-slim" in content
    assert "WORKDIR /app" in content
    assert "COPY requirements.txt ." in content
    assert 'CMD ["python", "app.py"]' in content


def test_missing_app_file(tmp_path):
    with pytest.raises(ValueError):
        generate_dockerfile(tmp_path)


def test_existing_dockerfile(tmp_path):
    (tmp_path / "app.py").write_text(
        "print('Hello')"
    )

    (tmp_path / "Dockerfile").write_text(
        "Existing Dockerfile"
    )

    with pytest.raises(FileExistsError):
        generate_dockerfile(tmp_path)
