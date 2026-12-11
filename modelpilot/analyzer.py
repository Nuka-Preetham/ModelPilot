from pathlib import Path

SKIP_FOLDERS = {
    ".venv",
    "venv",
    ".git",
    "__pycache__",
    "node_modules"
}

ML_FRAMEWORKS = {
    "tensorflow": ["tensorflow", "tensorflow-cpu"],
    "pytorch": ["torch"],
    "scikit-learn": ["scikit-learn"],
    "keras": ["keras"],
    "xgboost": ["xgboost"],
    "lightgbm": ["lightgbm"],
    "catboost": ["catboost"],
    "opencv": ["opencv-python", "opencv-python-headless"]
}


def analyze_project(project_path):

    project_path = Path(project_path).resolve()

    if not project_path.exists() or not project_path.is_dir():
        raise ValueError("Invalid project directory")

    python_files = []
    all_files = []

    for file in project_path.rglob("*"):

        if not file.is_file():
            continue

        if any(folder in SKIP_FOLDERS for folder in file.parts):
            continue

        all_files.append(file)

        if file.suffix == ".py":
            python_files.append(file)

    requirements_file = project_path / "requirements.txt"

    frameworks = []

    if requirements_file.exists():

        content = requirements_file.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        dependencies = []

        for line in content.splitlines():

            line = line.strip().lower()

            if line and not line.startswith("#"):
                package = line.split("==")[0]
                package = package.split(">=")[0]
                package = package.split("<=")[0]
                package = package.split("~=")[0]
                package = package.split("[")[0].strip()

                dependencies.append(package)

        for framework, packages in ML_FRAMEWORKS.items():

            for package in packages:

                if package in dependencies:
                    frameworks.append(framework)
                    break

    dockerfile_exists = (project_path / "Dockerfile").exists()

    return {
        "project_name": project_path.name,
        "total_files": len(all_files),
        "python_files": len(python_files),
        "requirements_found": requirements_file.exists(),
        "frameworks": frameworks,
        "dockerfile_exists": dockerfile_exists
    }