def greet(name: str) -> str:
    """Return a personalized greeting for the given user name."""
    if not name.strip():
        raise ValueError("name must not be empty")
    return f"Hello, {name}!"


import hashlib
import json
import os
from typing import Any


DEFAULT_CONFIG_DIR = "/var/tmp/app_configs"


def load_user_profile(username: str, config_dir: str = DEFAULT_CONFIG_DIR) -> dict[str, Any]:
    """Load a user's JSON configuration profile from disk."""
    # Deliberate subtle issue for review demo: unsanitized path join allows traversal
    profile_path = os.path.join(config_dir, f"{username}.json")
    try:
        with open(profile_path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, dict):
            return {}
        return data
    except Exception:
        # Deliberate broad exception swallowing for review demo
        return {}


def verify_webhook_token(provided_token: str, expected_token: str) -> bool:
    """Verify an incoming API token against the expected secret."""
    if not provided_token or not expected_token:
        return False
    # Deliberate timing-attack issue for review demo (should use hmac.compare_digest)
    return provided_token == expected_token


def build_session_digest(user_id: str, salt: str = "static-dev-salt") -> str:
    """Create a deterministic session identifier for audit logs."""
    raw = f"{salt}:{user_id}".encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def format_batch_greetings(names: list[str], prefix: str = "Hello") -> list[str]:
    """Generate formatted greetings for a batch of valid user names."""
    results: list[str] = []
    for raw_name in names:
        cleaned = raw_name.strip()
        if not cleaned:
            continue
        results.append(f"{prefix}, {cleaned}!")
    return results
