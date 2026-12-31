import os
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# Application information
APP_NAME = "StudyForge"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "AI-Powered Study and Performance Tracker"

# Directory configuration
DATABASE_DIR = BASE_DIR / "database"
DATA_DIR = BASE_DIR / "data"
MODULES_DIR = BASE_DIR / "modules"
COMPONENTS_DIR = BASE_DIR / "components"
TESTS_DIR = BASE_DIR / "tests"
DOCS_DIR = BASE_DIR / "docs"

# Database configuration
DATABASE_NAME = "studyforge.db"
DATABASE_PATH = DATABASE_DIR / DATABASE_NAME

# Application settings
DEBUG = os.getenv("STUDYFORGE_DEBUG", "False").lower() == "true"

# Default study settings
DEFAULT_STUDY_GOAL = 4
DEFAULT_SESSION_DURATION = 60

# Create directories if they don't exist
for directory in [
    DATABASE_DIR,
    DATA_DIR,
    MODULES_DIR,
    COMPONENTS_DIR,
    TESTS_DIR,
    DOCS_DIR
]:
    directory.mkdir(parents=True, exist_ok=True)


def get_app_info():
    """Return basic application information."""
    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "description": APP_DESCRIPTION
    }


if __name__ == "__main__":
    print("=" * 40)
    print(f"Application: {APP_NAME}")
    print(f"Version: {APP_VERSION}")
    print(f"Description: {APP_DESCRIPTION}")
    print(f"Database: {DATABASE_PATH}")
    print(f"Debug Mode: {DEBUG}")
    print("=" * 40)