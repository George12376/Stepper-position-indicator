import os
import sys

# Pridani korene projektu a slozky lib/ do cesty pro Sphinx autodoc
sys.path.insert(0, os.path.abspath(".."))
sys.path.insert(0, os.path.abspath("../lib"))

project = "Stepper Position Indicator"
author = "Jiří Vocilka, Ondřej Chmela, Martin Kovář, Matěj Nachtnebel"
release = "1.0"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

# Ignorovani MicroPython modulu pri generovani dokumentace na PC
autodoc_mock_imports = [
    "machine",
    "micropython",
    "uasyncio",
    "utime",
    "framebuf",
    "network",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

html_theme = "sphinx_rtd_theme"

autoclass_content = "both"
autodoc_member_order = "bysource"
