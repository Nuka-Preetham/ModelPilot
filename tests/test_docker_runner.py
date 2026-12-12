
import subprocess

import pytest

from modelpilot.docker_runner import build_image, run_container


def test_build_image_success(tmp_path, monkeypatch):
    (tmp_path / "Dockerfile").write_text("FROM python:3.12-slim")

    def mock_run(*args, **kwargs):
        return subprocess.CompletedProcess(
            args[0], 0, stdout="Build successful", stderr=""
        )

    monkeypatch.setattr(subprocess, "run", mock_run)

    result = build_image(str(tmp_path), "test-image")

    assert result == "Build successful"


def test_build_image_missing_dockerfile(tmp_path):
    with pytest.raises(FileNotFoundError):
        build_image(str(tmp_path), "test-image")


def test_build_image_failure(tmp_path, monkeypatch):
    (tmp_path / "Dockerfile").write_text("FROM python:3.12-slim")

    def mock_run(*args, **kwargs):
        return subprocess.CompletedProcess(
            args[0], 1, stdout="", stderr="Docker build failed"
        )

    monkeypatch.setattr(subprocess, "run", mock_run)

    with pytest.raises(RuntimeError, match="Docker build failed"):
        build_image(str(tmp_path), "test-image")


def test_run_container_success(monkeypatch):
    def mock_run(*args, **kwargs):
        return subprocess.CompletedProcess(
            args[0], 0, stdout="Container started", stderr=""
        )

    monkeypatch.setattr(subprocess, "run", mock_run)

    result = run_container("test-image", "test-container")

    assert result == "Container started"


def test_run_container_failure(monkeypatch):
    def mock_run(*args, **kwargs):
        return subprocess.CompletedProcess(
            args[0], 1, stdout="", stderr="Container failed"
        )

    monkeypatch.setattr(subprocess, "run", mock_run)

    with pytest.raises(RuntimeError, match="Container failed"):
        run_container("test-image", "test-container")
