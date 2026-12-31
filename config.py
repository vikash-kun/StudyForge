import os
from pathlib import Path
from dotenv import load_dotenv

# Project root
BASE_DIR = Path(__file__).resolve().parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Application information
APP_NAME = "StudyForge"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "AI-Powered Study and Performance Tracker"

# Environment settings
ENVIRONMENT = os.getenv("STUDYFORGE_ENV", "production")

DEBUG = os.getenv(
    "STUDYFORGE_DEBUG", "False"
).lower() == "true"

# Directories
DATABASE_DIR = BASE_DIR / "database"
DATA_DIR = BASE_DIR / "data"
MODULES_DIR = BASE_DIR / "modules"
COMPONENTS_DIR = BASE_DIR / "components"
TESTS_DIR = BASE_DIR / "tests"
DOCS_DIR = BASE_DIR / "docs"

# Database configuration
DATABASE_NAME = os.getenv(
    "STUDYFORGE_DATABASE", "studyforge.db"
)

DATABASE_PATH = DATABASE_DIR / DATABASE_NAME

# Study configuration
DEFAULT_STUDY_GOAL = int(
    os.getenv("STUDYFORGE_STUDY_GOAL", "4")
)

DEFAULT_SESSION_DURATION = 60

# Create required directories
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
    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "description": APP_DESCRIPTION,
        "environment": ENVIRONMENT,
        "debug": DEBUG
    }


if __name__ == "__main__":
    print(get_app_info())
    print(f"Database path: {DATABASE_PATH}")
    print(f"Daily study goal: {DEFAULT_STUDY_GOAL} hours")