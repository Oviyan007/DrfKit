import os
from jinja2 import Environment, FileSystemLoader

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")

env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))


def render_project(project_name: str):
    context = {"project_name": project_name}

    os.makedirs(project_name, exist_ok=True)

    template = env.get_template("project/manage.py.j2")
    content = template.render(context)

    with open(os.path.join(project_name, "manage.py"), "w") as f:
        f.write(content)

    print(f"✔ Project '{project_name}' created")