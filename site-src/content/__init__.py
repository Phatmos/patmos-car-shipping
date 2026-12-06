"""Content modules. Each module registers pages via core.page(...)."""
import importlib
MODULES = ['services', 'cost', 'routes', 'cities', 'pairs', 'guides', 'company', 'landing', 'legal', 'deals']

def load_all():
    for m in MODULES:
        importlib.import_module('content.' + m).build()
