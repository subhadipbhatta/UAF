"""
Root-level pytest configuration.
This file is loaded BEFORE tests/conftest.py and before test collection.
"""
import os

# Force Playwright to use sync mode - CRITICAL: Must be set before any Playwright imports
os.environ["PLAYWRIGHT_PYTHON_LOOP"] = "sync"

# Apply nest_asyncio to allow sync API in async context
try:
    import nest_asyncio
    nest_asyncio.apply()
except ImportError:
    pass
