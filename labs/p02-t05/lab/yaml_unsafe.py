"""safe_load against a loader that builds arbitrary Python objects."""
import yaml

payload = "!!python/object/apply:os.getcwd []"
try:
    yaml.safe_load(payload)
except yaml.YAMLError as exc:
    print("safe_load  :", type(exc).__name__, "-", str(exc).splitlines()[0])
print("unsafe_load:", yaml.unsafe_load(payload), "<- os.getcwd() ran")
