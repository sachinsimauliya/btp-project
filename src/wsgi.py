"""
WSGI entry point for production deployment.
This file is used by gunicorn to serve the Flask application.
"""
import os
import sys

# Get the directory where this file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Add the src directory to the Python path
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Change to src directory for relative imports
os.chdir(BASE_DIR)

from app import app

if __name__ == "__main__":
    app.run()

