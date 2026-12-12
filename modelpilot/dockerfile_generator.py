from pathlib import Path


def generate_dockerfile(project_path):

    project_path = Path(project_path).resolve()

    if not project_path.exists() or not project_path.is_dir():
        raise ValueError("Invalid project directory")

    dockerfile_path = project_path / "Dockerfile"

    if dockerfile_path.exists():
        raise FileExistsError("Dockerfile already exists")

    app_file = None

    if (project_path / "app.py").exists():
        app_file = "app.py"

    elif (project_path / "main.py").exists():
        app_file = "main.py"

    if app_file is None:
        raise ValueError(
            "No app.py or main.py found in project"
        )

    dockerfile_content = [
        "FROM python:3.12-slim",
        "",
        "WORKDIR /app",
        ""
    ]

    requirements_file = project_path / "requirements.txt"

    if requirements_file.exists():
        dockerfile_content.extend([
            "COPY requirements.txt .",
            "RUN pip install --no-cache-dir -r requirements.txt",
            ""
        ])

    dockerfile_content.extend([
        "COPY . .",
        "",
        f'CMD ["python", "{app_file}"]'
    ])

    dockerfile_path.write_text(
        "\n".join(dockerfile_content) + "\n",
        encoding="utf-8"
    )

    return dockerfile_path