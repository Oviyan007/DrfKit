import typer
from drfkit.commands import new

cli = typer.Typer(name="drfkit", help="A CLI tool for scaffolding DRF projects")

# Register the 'new' group which contains 'project' and 'app' commands
cli.add_typer(new.app_cmd, name="new")

if __name__ == "__main__":
    cli()