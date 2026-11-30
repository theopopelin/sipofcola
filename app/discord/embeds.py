DAILY_LIMIT = 8


def sip_embed(stats: dict):
    return {
        "title": "🥤 Sip of Cola",
        "color": 0x5865F2,
        "fields": [
            {
                "name": "Daily glass",
                "value": f"{stats['daily_sips']}/{DAILY_LIMIT}",
                "inline": False
            },
            {
                "name": "Total sips",
                "value": str(stats["total_sips"]),
                "inline": False
            }
        ]
    }


def limit_embed(stats: dict):
    return {
        "title": "🥤 Glass is empty",
        "description": (
            "You've already taken 8 sips today.\n"
        ),
        "color": 0xED4245,
        "fields": [
            {
                "name": "Today's glass",
                "value": f"{stats['daily_sips']}/{DAILY_LIMIT}",
                "inline": False
            },
            {
                "name": "Total sips",
                "value": str(stats["total_sips"]),
                "inline": False
            }
        ]
    }
