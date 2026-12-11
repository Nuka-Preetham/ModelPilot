
import typer

from .analyzer import analyze_project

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
        typer.echo(
            f"Requirements Found: {result['requirements_found']}"
        )
        typer.echo(
            f"ML Frameworks: {', '.join(result['frameworks']) or 'None detected'}"
        )
        typer.echo(
            f"Dockerfile Exists: {result['dockerfile_exists']}"
        )
        typer.echo("==============================\n")

    except (ValueError, OSError) as error:
        typer.echo(f"Error: {error}", err=True)
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
