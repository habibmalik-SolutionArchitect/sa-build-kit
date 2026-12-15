"""The same YAML read by a YAML 1.1 parser (PyYAML) and a YAML 1.2 parser (ruamel.yaml)."""
import yaml
from ruamel.yaml import YAML

text = open("site.yaml", encoding="utf-8").read()
print(text)
old = yaml.safe_load(text)
new = YAML(typ="safe").load(text)
print(f"{'key':<14}{'PyYAML (1.1)':<30}{'ruamel.yaml (1.2)'}")
for key in old:
    print(f"{key:<14}{old[key]!r:<30}{new[key]!r}")
