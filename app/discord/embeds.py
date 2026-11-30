DAILY_LIMIT = 8


def sip_embed(stats: dict):
    return {
        "title": "<:cola:1577000628159258856> Sip of Cola",
        "color": 0xF40009,
        "fields": [
            {
                "name": "Daily glass",
                "value": f"{stats['daily_sips']}/{DAILY_LIMIT}",
                "inline": True
            },
            {
                "name": "Total sips",
                "value": str(stats["total_sips"]),
                "inline": True
            }
        ]
    }


def limit_embed(stats: dict):
    return {
        "title": "🥤 Empty",
        "description": (
            "You've already taken 8 sips today.\n"
        ),
        "color": 0xF40009,
        "fields": [
            {
                "name": "Daily glass",
                "value": f"{stats['daily_sips']}/{DAILY_LIMIT}",
                "inline": True
            },
            {
                "name": "Total sips",
                "value": str(stats["total_sips"]),
                "inline": True
            }
        ]
    }
