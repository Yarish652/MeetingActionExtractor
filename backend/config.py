import os
from pathlib import Path


def _load_env_file() -> None:
    env_path = Path(__file__).with_name(".env")
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")

        if key and key not in os.environ:
            os.environ[key] = value


_load_env_file()

OPEN_ROUTER_API_KEY = os.getenv("OPEN_ROUTER_API_KEY")
MODEL_NAME = "openai/gpt-oss-20b:free"
BASE_URL = "https://openrouter.ai/api/v1"
MAX_TOKENS = 400
TEMPERATURE = 0.2


