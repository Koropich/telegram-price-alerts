# Telegram price alerts

A single-recipient Python 3.10+ notifier for USD price crossings. Uses the standard library, CoinGecko simple price and Telegram Bot API.

## Setup

1. Create a bot with @BotFather and send it /start in a private chat.
2. Set TELEGRAM_TOKEN and TELEGRAM_CHAT_ID in your local environment. Use your numeric chat ID. Keep the token private.
3. Set TARGET_USD to a positive price and optionally COIN_ID to a CoinGecko identifier (default solana).
4. Run `python bot.py`. Leave it running. Run `python -m unittest` for offline tests.

The first quote sets a baseline. Polls every 90 seconds. Sends on crossing in either direction. Failures retry on the next poll. State resets on restart. Short moves between polls can be missed. No trades or wallet access.

AI-assisted portfolio project by Koropich.
