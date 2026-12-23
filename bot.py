import json
import math
import os
import time
from urllib.parse import urlencode
from urllib.request import urlopen


def crossing(previous, current, target):
    if previous is None:
        return None
    if previous < target <= current:
        return "up"
    if previous > target >= current:
        return "down"
    return None


def request(url, **fields):
    data = urlencode(fields).encode() if fields else None
    with urlopen(url, data=data, timeout=15) as response:
        return json.load(response)


def main():
    token = os.environ["TELEGRAM_TOKEN"]
    chat = os.environ["TELEGRAM_CHAT_ID"]
    target = float(os.environ["TARGET_USD"])
    if not math.isfinite(target) or target <= 0:
        raise ValueError("Expected a positive target")
    coin = os.getenv("COIN_ID", "solana").lower()
    url = "https://api.coingecko.com/api/v3/simple/price?" + urlencode(
        {"ids": coin, "vs_currencies": "usd"}
    )
    previous = None
    while True:
        try:
            current = float(request(url)[coin]["usd"])
            if not math.isfinite(current) or current <= 0:
                raise ValueError()
            direction = crossing(previous, current, target)
            if direction:
                result = request(
                    f"https://api.telegram.org/bot{token}/sendMessage",
                    chat_id=chat,
                    text=f"{coin} crossed ${target:g} {direction}. Now ${current:g}",
                )
                if not result["ok"]:
                    raise ValueError()
            previous = current
            print(coin, current, flush=True)
        except (OSError, ValueError, KeyError, TypeError):
            print("Check network, coin ID and bot settings. Retrying in 90s.")
        time.sleep(90)


if __name__ == "__main__":
    main()
