import os
from telethon.sync import TelegramClient

# 🔑 API Credentials
api_id = 8513742          # ← replace
api_hash = "06e2cb1486c1baadf9920a87b765c3ee"

client = TelegramClient("session", api_id, api_hash)

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


async def main():

    link = input("Enter Telegram message link: ")

    parts = link.split("/")
    chat = parts[-2]
    msg_id = int(parts[-1])

    message = await client.get_messages(chat, ids=msg_id)

    if message.file:

        file_path = await message.download_media(DOWNLOAD_DIR)

        print("✅ Downloaded:", file_path)

    else:
        print("❌ No file found")


with client:
    client.loop.run_until_complete(main())
