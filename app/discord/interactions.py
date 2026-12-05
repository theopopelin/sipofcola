import json
import os

from dotenv import load_dotenv
from fastapi import APIRouter, Request, Response
from nacl.exceptions import BadSignatureError
from nacl.signing import VerifyKey

from app.services.sip_service import register_sip
from app.discord.embeds import sip_embed, limit_embed

load_dotenv()

router = APIRouter()

PUBLIC_KEY = os.getenv("DISCORD_PUBLIC_KEY")


def verify_signature(signature: str, timestamp: str, body: bytes) -> bool:
    try:
        verify_key = VerifyKey(bytes.fromhex(PUBLIC_KEY))

        verify_key.verify(
            timestamp.encode() + body,
            bytes.fromhex(signature)
        )

        return True

    except (BadSignatureError, ValueError, TypeError):
        return False


@router.post("/interactions")
async def interactions(request: Request):
    body = await request.body()

    signature = request.headers.get("X-Signature-Ed25519")
    timestamp = request.headers.get("X-Signature-Timestamp")

    if not signature or not timestamp:
        return Response(status_code=401)

    if not PUBLIC_KEY or not verify_signature(signature, timestamp, body):
        return Response(status_code=401)

    try:
        interaction = json.loads(body)
    except json.JSONDecodeError:
        return Response(status_code=400)

    # Discord endpoint verification
    if interaction["type"] == 1:
        return {"type": 1}

    # Slash command
    if interaction["type"] != 2:
        return {"type": 1}

    if interaction["data"]["name"] != "sipofcola":
        return {"type": 1}

    user = interaction.get("user")

    if user is None:
        user = interaction.get("member", {}).get("user")

    if user is None:
        return {
            "type": 4,
            "data": {
                "content": "Unable to identify user.",
                "flags": 64
            }
        }

    try:
        stats = await register_sip(user["id"])

        embed = (
            sip_embed(stats)
            if stats["success"]
            else limit_embed(stats)
        )

        return {
            "type": 4,
            "data": {
                "embeds": [embed]
            }
        }

    except (OSError, ValueError, RuntimeError):
        return {
            "type": 4,
            "data": {
                "content": "Unable to process your sip. Please try again.",
                "flags": 64
            }
        }
