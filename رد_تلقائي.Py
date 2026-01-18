from telethon import TelegramClient, events
import asyncio
from datetime import datetime, timedelta
import os
import json

API_ID = #api id
API_HASH = "api hash"
session_name = "my_session"


reply_text = "الرد التلقائي\n\n هلا وغلا باللي نور الخاص تبعي،، \nحاليا انا مش موجود بس افتح برد عليك🤍"


file_text = "reply_message.json"


if os.path.exists(file_text):
	with open(file_text, 'r') as f:
		
		replied_message = set(json.load(f))
		
else:
	replied_message = set()
	
	
	
	
nawaf = TelegramClient(session_name, API_ID, API_HASH)


@nawaf.on(events.NewMessage(incoming=True))
async def handel_message(event):
	
	if not event.is_private:
		return 
		
	sender_id = event.sender_id
	message_id = event.id
	
	print(f"[{datetime.now()}] رسالة جديدة من {sender_id} - ID: {message_id}")
	
	await asyncio.sleep(30)
	
	if str(message_id) not in replied_message:
	       await nawaf.send_message(sender_id, reply_text)
	       replied_message.add(str(message_id))
	       with open(file_text, 'w') as f:
	       	json.dump(list(replied_message), f)
	       	print(f"[{datetime.now()}] تم إرسال رد تلقائي إلى {sender_id}")

@nawaf.on(events.NewMessage(outgoing=True))
async def track_replies(event):
    if event.reply_to_msg_id:
        replied_message.add(str(event.reply_to_msg_id))
        with open(file_text, 'w') as f:
            json.dump(list(replied_message), f)
        print(f"[{datetime.now()}] تم تسجيل رد يدوي على رسالة ID: {event.reply_to_msg_id}")


with nawaf:
    print("✅ البوت يعمل الآن...")
    nawaf.run_until_disconnected()
	
	

		
		
