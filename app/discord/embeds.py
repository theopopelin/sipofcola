DAILY_LIMIT = 8


def sip_embed(stats: dict):
    return {
        "title": "<:cola:1576995823252934747> Sip of Cola",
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
        "title": "🥤 Empty",
        "description": (
            "You've already taken 8 sips today.\n"
        ),
        "color": 0xED4245,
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
