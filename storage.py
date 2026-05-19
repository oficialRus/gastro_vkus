import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
SEEN_USERS_FILE = DATA_DIR / "seen_users.json"


def _load_seen() -> set[int]:
    if not SEEN_USERS_FILE.exists():
        return set()
    try:
        data = json.loads(SEEN_USERS_FILE.read_text(encoding="utf-8"))
        return {int(uid) for uid in data}
    except (json.JSONDecodeError, TypeError, ValueError):
        return set()


def _save_seen(seen: set[int]) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    SEEN_USERS_FILE.write_text(
        json.dumps(sorted(seen), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def is_new_user(user_id: int) -> bool:
    return user_id not in _load_seen()


def mark_user_seen(user_id: int) -> None:
    seen = _load_seen()
    seen.add(user_id)
    _save_seen(seen)
