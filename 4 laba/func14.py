from jinja2 import Template
def f14():
    return Template("Шаблон каже: Привіт {{ name }}").render(name="Румпельштільцхен")