from jinja2 import Environment, FileSystemLoader
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = BASE_DIR / "templates"

env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))

def render(template_path: str, destination: Path, context: dict):
    template = env.get_template(template_path)
    content = template.render(**context)

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(content)