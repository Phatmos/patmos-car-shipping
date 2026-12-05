#!/usr/bin/env python3
"""Build all content pages: python3 site-src/build.py  (see core.py for settings)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import main
main()
