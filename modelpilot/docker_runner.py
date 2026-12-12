
import subprocess
from pathlib import Path


def build_image(project_path: str, image_name: str):

    project_path = Path(project_path).resolve()

    if not project_path.exists() or not project_path.is_dir():
        raise ValueError("Invalid project directory")

    dockerfile = project_path / "Dockerfile"

    if not dockerfile.exists():
        raise FileNotFoundError("Dockerfile not found")

    result = subprocess.run(
        ["docker", "build", "-t", image_name, "."],
        cwd=project_path,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return result.stdout


def run_container(image_name: str, container_name: str):

    result = subprocess.run(
        [
            "docker",
            "run",
            "--name",
            container_name,
            image_name
        ],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    return result.stdout
