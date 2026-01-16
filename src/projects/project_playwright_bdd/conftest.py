"""
Root-level pytest configuration for Playwright BDD.
This file is loaded BEFORE tests/conftest.py and before test collection.
Now using Playwright async API - no need for nest_asyncio patches.
"""
import os
import sys

# Add framework src to path if not already there
framework_src = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
if framework_src not in sys.path:
    sys.path.insert(0, framework_src)
