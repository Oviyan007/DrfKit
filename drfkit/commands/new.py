import typer
import secrets
import string
from pathlib import Path
from drfkit.utils.template import render

app_cmd= typer.Typer(help="Create new DRF projects or apps")

def generate_secret_key(length=50):
    """Generate a cryptographically secure random string."""
    chars = string.ascii_letters + string.digits + string.punctuation
    # Ensure we don't use characters that might break .env files or Python strings easily (optional)
    # For simplicity, we just pick from the standard set:
    return ''.join(secrets.choice(chars) for _ in range(length))
@app_cmd.command()
def project(name: str):
    """
    Scaffold a new DRF project with split settings and clean structure.
    """
    root = Path(name)
    
    if root.exists():
        typer.secho(f"Error: Directory '{name}' already exists.", fg=typer.colors.RED)
        raise typer.Exit(1)
    # Generate the key here
    secret_key = generate_secret_key()
    context = {"project_name": name,"secret_key": secret_key}

    # Define folder structure
    dirs = [
        root / "config" / "settings",
        root / "apps",
        root / "scripts",
        root / "requirements"
    ]

    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)

    # Create __init__.py for python packages
    (root / "apps").joinpath("__init__.py").touch()
    (root / "config").joinpath("__init__.py").touch()

    # Define files to render
    files = {
        "project/manage.py.j2": root / "manage.py",
        "project/urls.py.j2": root / "config" / "urls.py",
        "project/wsgi.py.j2": root / "config" / "wsgi.py",
        "project/asgi.py.j2": root / "config" / "asgi.py",
        "project/settings/base.py.j2": root / "config" / "settings" / "base.py",
        "project/settings/dev.py.j2": root / "config" / "settings" / "dev.py",
        "project/settings/prod.py.j2": root / "config" / "settings" / "prod.py",
        "project/settings/__init__.py.j2": root / "config" / "settings" / "__init__.py",
        "project/env.j2": root / ".env",
        "project/requirements/base.txt.j2": root / "requirements" / "base.txt",
    }

    with typer.progressbar(files.items(), label="Generating files") as progress_bar:
        for template, dest in progress_bar:
            render(template, dest, context)

    typer.secho(f"\n✔ Project '{name}' created successfully!", fg=typer.colors.GREEN)
    typer.echo(f"  cd {name}")
    typer.echo(f"  python -m venv venv &&  venv/bin/activate")
    typer.echo(f"  pip install -r requirements/base.txt")

@app_cmd.command()
def app(name: str):
    """
    Scaffold a new DRF app inside the 'apps/' directory.
    """
    # We assume this command is run inside a drfkit-generated project root
    app_dir = Path("apps") / name

    if app_dir.exists():
        typer.secho(f"Error: App '{name}' already exists in apps/.", fg=typer.colors.RED)
        raise typer.Exit(1)
    
    if not Path("apps").exists():
        typer.secho("Error: 'apps' directory not found. Are you in a drfkit project root?", fg=typer.colors.RED)
        raise typer.Exit(1)

    app_dir.mkdir(parents=True, exist_ok=True)
    
    context = {"app_name": name}

    files = {
        "app/models.py.j2": app_dir / "models.py",
        "app/serializers.py.j2": app_dir / "serializers.py",
        "app/views.py.j2": app_dir / "views.py",
        "app/urls.py.j2": app_dir / "urls.py",
        "app/tests.py.j2": app_dir / "tests.py",
        "app/admin.py.j2": app_dir / "admin.py",
        "app/apps.py.j2": app_dir / "apps.py",
        "app/__init__.py.j2": app_dir / "__init__.py",
    }

    for template, dest in files.items():
        render(template, dest, context)

    typer.secho(f"✔ App '{name}' created at apps/{name}", fg=typer.colors.GREEN)
    typer.echo(f"  Don't forget to add 'apps.{name}' to INSTALLED_APPS in config/settings/base.py")