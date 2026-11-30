import asyncio
import json
import os

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


DATA_FILE = Path("/data/data.json")

DAILY_LIMIT = 8
TIMEZONE = ZoneInfo("Europe/Paris")

data_lock = asyncio.Lock()


def load_data():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not DATA_FILE.exists():
        return {"users": {}}

    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict) or not isinstance(data.get("users"), dict):
        raise ValueError("Invalid data structure")

    return data


def save_data(data):
    temporary_file = DATA_FILE.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    os.replace(temporary_file, DATA_FILE)


async def register_sip(user_id: str):
    async with data_lock:
        data = load_data()

        today = datetime.now(TIMEZONE).date().isoformat()

        user = data["users"].setdefault(
            user_id,
            {
                "total_sips": 0,
                "daily_sips": 0,
                "last_sip_date": today
            }
        )

        # Reset daily counter
        if user["last_sip_date"] != today:
            user["daily_sips"] = 0
            user["last_sip_date"] = today

        # Check daily limit
        if user["daily_sips"] >= DAILY_LIMIT:
            return {
                "success": False,
                "total_sips": user["total_sips"],
                "daily_sips": user["daily_sips"]
            }

        # Register sip
        user["daily_sips"] += 1
        user["total_sips"] += 1

        save_data(data)

        return {
            "success": True,
            "total_sips": user["total_sips"],
            "daily_sips": user["daily_sips"]
        }
