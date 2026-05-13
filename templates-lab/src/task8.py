# import Jinja2 library and PyYAML
from jinja2 import Environment, FileSystemLoader
import yaml

# Declare template environment
ENV = Environment(loader=FileSystemLoader('.'))


def get_interface_speed(interface_name):
    """get_interface_speed returns default Mbps based on interface type"""
    if 'gigabit' in interface_name.lower():
        return 1000
    if 'fast' in interface_name.lower():
        return 100


# Register custom filter in Jinja environment
ENV.filters['get_interface_speed'] = get_interface_speed

# Load template
template = ENV.get_template("template-task8.j2")

# Load YAML data
with open("data-task7.yml") as f:
    interfaces = yaml.safe_load(f)

# Render template
print(template.render(interface_list=interfaces))
