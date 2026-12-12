
import typer

from .analyzer import analyze_project
from .dockerfile_generator import generate_dockerfile
from .docker_runner import build_image, run_container

app = typer.Typer(
    help="ModelPilot - MLOps Automation Platform"
)


@app.command()
def analyze(project_path: str):
    """Analyze a machine learning project."""

    try:
        result = analyze_project(project_path)

        typer.echo("\n===== MODELPILOT ANALYSIS =====")
        typer.echo(f"Project Name: {result['project_name']}")
        typer.echo(f"Total Files: {result['total_files']}")
        typer.echo(f"Python Files: {result['python_files']}")
        typer.echo(f"Requirements Found: {result['requirements_found']}")
        typer.echo(
            f"ML Frameworks: {', '.join(result['frameworks']) or 'None detected'}"
        )
        typer.echo(f"Dockerfile Exists: {result['dockerfile_exists']}")
        typer.echo("==============================\n")

    except (ValueError, OSError) as error:
        typer.echo(f"Error: {error}", err=True)
        raise typer.Exit(code=1)


@app.command("generate-dockerfile")
def generate_dockerfile_command(project_path: str):
    """Generate a Dockerfile for a Python project."""

    try:
        dockerfile_path = generate_dockerfile(project_path)

        typer.echo("\nDockerfile generated successfully!")
        typer.echo(f"Location: {dockerfile_path}")

    except (ValueError, OSError) as error:
        typer.echo(f"Error: {error}", err=True)
        raise typer.Exit(code=1)


@app.command()
def build(project_path: str, image_name: str = "modelpilot-app"):
    """Build a Docker image."""

    try:
        typer.echo("\nBuilding Docker image...")
        output = build_image(project_path, image_name)
        typer.echo(output)
        typer.echo("Docker image built successfully!")

    except (ValueError, OSError, RuntimeError) as error:
        typer.echo(f"Error: {error}", err=True)
        raise typer.Exit(code=1)


@app.command()
def run(image_name: str = "modelpilot-app",
        container_name: str = "modelpilot-container"):
    """Run a Docker container."""

    try:
        typer.echo("\nRunning Docker container...")
        output = run_container(image_name, container_name)
        typer.echo(output)
        typer.echo("Container executed successfully!")

    except (OSError, RuntimeError) as error:
        typer.echo(f"Error: {error}", err=True)
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
