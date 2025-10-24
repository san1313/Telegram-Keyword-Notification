from telethon import TelegramClient
import os
from dotenv import load_dotenv

load_dotenv()

api_id = os.getenv("API_ID")
api_hash = os.getenv('API_HASH')
target_room_id = int(os.getenv('TARGET_ROOMID'))
session_name = os.getenv("SESSION_NAME")

client = TelegramClient(session_name, api_id, api_hash)

async def main():
    # 특정 채팅방의 마지막 채팅 내역을 limit 개 까지 출력합니다. 테스트용 
    async with client:
        history = await client.get_messages(target_room_id, limit=5)
        for message in history:
            print(message.sender.id, message.text)

client.loop.run_until_complete(main())