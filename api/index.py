import os
import sys

BACKEND_ROOT = os.path.join(os.path.dirname(__file__), "..", "backend")
BACKEND_ROOT = os.path.abspath(BACKEND_ROOT)
if BACKEND_ROOT not in sys.path:
    sys.path.insert(0, BACKEND_ROOT)

from app.main import app

handler = app
