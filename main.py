from datetime import datetime
from telethon import TelegramClient, events
import os
from dotenv import load_dotenv
import telegram

load_dotenv()

api_id = os.getenv("API_ID")
api_hash = os.getenv('API_HASH')
target_room_id = int(os.getenv('TARGET_ROOMID'))
noti_room_id = int(os.getenv('NOTI_ROOM_ID'))
session_name = os.getenv("SESSION_NAME")
keyword = os.getenv("KEYWORD")
bot_token = os.getenv("BOT_TOKEN")
bot = None
if bot_token:
    bot = telegram.Bot(token=bot_token)

client = TelegramClient(session_name, api_id, api_hash)

# 봇을 통해 메시지를 보냅니다.
async def send_bot_message(message):
    await bot.send_message(chat_id=noti_room_id, text=message)

# 이벤트가 발생하면 메시지에서 키워드를 감지해 봇에게 전달합니다.
async def my_event_handler(event):
        now = datetime.now()
        print("메시지 수신 :", now.date(), now.time())
        if event.message.message.find(keyword) != -1:
            print("키워드 감지됨")
            # 실시간 알림이 필요하지 않은 경우, 아래 봇 알림을 주석 처리하고 전달 기능을 사용해도 무방합니다.
            await send_bot_message(event.message.message) # 봇 알림
            # await client.forward_messages(my_room_id, event.message) # 전달 기능

async def main():
    await client.start()
    print("작동중...")
    client.add_event_handler(my_event_handler, events.NewMessage(chats=target_room_id)) # 새 메시지가 발생하면 이벤트 감지
    await client.run_until_disconnected()

with client:
    client.loop.run_until_complete(main())