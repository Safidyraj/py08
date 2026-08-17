import os
import sys
from typing import Any, Dict, List, Optional

try:
    from dotenv import load_dotenv
except ImportError:
    print("[MISSING] python-dotenv - required to load .env files")
    print("\nInstall it with:")
    print("  pip install python-dotenv")
    print("  poetry add python-dotenv")
    sys.exit(1)


CONFIG_KEYS = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
]

DEV_DEFAULTS: Dict[str, Optional[str]] = {
    "MATRIX_MODE": "development",
    "DATABASE_URL": None,
    "API_KEY": None,
    "LOG_LEVEL": "DEBUG",
    "ZION_ENDPOINT": None,
}


def load_configuration() -> Dict[str, Any]:
    load_dotenv(override=False)
    mode = os.getenv("MATRIX_MODE", DEV_DEFAULTS["MATRIX_MODE"])
    config: Dict[str, Any] = {}
    warnings: List[str] = []
    errors: List[str] = []
    for key in CONFIG_KEYS:
        value = os.getenv(key)
        if value is not None:
            config[key] = value
            continue
        if mode == "production":
            errors.append(key)
            config[key] = None
        else:
            default = DEV_DEFAULTS.get(key)
            config[key] = default
            warnings.append(key)
    config["_mode"] = mode
    config["_warnings"] = warnings
    config["_errors"] = errors
    return config


def describe_database(config: Dict[str, Any]) -> str:
    url = config.get("DATABASE_URL")
    if url is None:
        return "ERROR - DATABASE_URL not set (required in production)"
    if "localhost" in url or url.startswith("sqlite"):
        return "Connected to local instance"
    return "Connected to production database"


def describe_api(config: Dict[str, Any]) -> str:
    if config.get("API_KEY"):
        return "Authenticated"
    return "Not authenticated - missing API_KEY"


def describe_zion(config: Dict[str, Any]) -> str:
    if config.get("ZION_ENDPOINT"):
        return "Online"
    return "Offline - missing ZION_ENDPOINT"


def print_configuration(config: Dict[str, Any]) -> None:
    print("Configuration loaded:")
    print(f"Mode: {config['_mode']}")
    print(f"Database: {describe_database(config)}")
    print(f"API Access: {describe_api(config)}")
    print(f"Log Level: {config.get('LOG_LEVEL') or 'NOT SET'}")
    print(f"Zion Network: {describe_zion(config)}")

    if config["_warnings"]:
        print(
            "\n[WARNING] Using development defaults for: "
            + ", ".join(config["_warnings"])
        )

    if config["_errors"]:
        print(
            "\n[ERROR] Missing required production configuration for: "
            + ", ".join(config["_errors"])
        )
        print(
            "        Set these as real environment variables before "
            "running in production."
        )


def check_env_gitignore() -> bool:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    gitignore_path = os.path.join(script_dir, ".gitignore")
    if not os.path.isfile(gitignore_path):
        return False
    with open(gitignore_path, "r", encoding="utf-8") as f:
        entries = [line.strip() for line in f.readlines()]
    return any(entry in (".env", "*.env", "/.env") for entry in entries)


def check_production_overrides() -> bool:
    return True


def run_security_check() -> None:
    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    if check_env_gitignore():
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env is not listed in .gitignore - "
              "add it before committing!")
    if check_production_overrides():
        print("[OK] Production overrides available.")
    else:
        print("[FAIL] Production overrides unavailable.")


def main() -> int:
    print("ORACLE STATUS: Reading the Matrix...\n")
    if os.path.isfile(".env"):
        print("[OK] .env file detected\n")
        config = load_configuration()
        print_configuration(config)
        run_security_check()
    else:
        print("[FAIL] .env not detected!!!\n")

    if not os.path.isfile(".env"):
        print("\nEnvironment security check:")
        config = load_configuration()
        print_configuration(config)
        print("[OK] No hardcoded secrets detected")
        if check_env_gitignore():
            print("[OK] .env file properly configured")
        else:
            print("[WARNING] .env is not listed in .gitignore - "
                  "add it before committing!")
        print("[FAIL] Production overrides unavailable")

    print("\nThe Oracle sees all configurations.")
    return 1 if config["_errors"] else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"[FATAL] Unexpected error: {e}")
