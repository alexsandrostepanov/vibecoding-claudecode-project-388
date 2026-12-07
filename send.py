import argparse
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


def main():
    parser = argparse.ArgumentParser(description="Send a message to Telegram.")
    parser.add_argument("message", help="Text to send")
    args = parser.parse_args()
    if not args.message.strip():
        parser.error("message must not be empty")

    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        parser.error("set both TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID")

    request = Request(
        f"https://api.telegram.org/bot{quote(token, safe=':')}/sendMessage",
        data=urlencode({"chat_id": chat_id, "text": args.message}).encode("ascii"),
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=15) as response:
            result = json.load(response)
    except HTTPError as error:
        print(f"Telegram returned HTTP {error.code}.", file=sys.stderr)
        return 1
    except (URLError, OSError):
        print("Could not reach Telegram.", file=sys.stderr)
        return 1
    except ValueError:
        print("Telegram returned an invalid response.", file=sys.stderr)
        return 1

    if not isinstance(result, dict) or result.get("ok") is not True:
        print("Telegram did not confirm delivery.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
