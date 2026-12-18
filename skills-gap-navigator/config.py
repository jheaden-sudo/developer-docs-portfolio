from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent

ONET_VERSION = "31.1"
ONET_RELEASE = f"db_{ONET_VERSION.replace('.', '_')}_json"

DATA_DIR = PROJECT_ROOT / "data" / ONET_RELEASE
OUTPUT_DIR = PROJECT_ROOT / "output"