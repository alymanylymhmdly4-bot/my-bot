import os
import sys
from telethon import TelegramClient

# محاولة جلب الإعدادات من ملف config
try:
    from config import API_ID, API_HASH
except:
    API_ID = 264222026 # ضع رقمك هنا لو ما اشتغل
    API_HASH = "80562e847669527ec567634f19b2801e"

client = TelegramClient('session_wesam', API_ID, API_HASH)

async def main():
    print("--- تم تشغيل سورس زدثون بنجاح يا وسام! ???️ ---")
    await client.start()
    print("تم تسجيل الدخول بنجاح! البوت الآن قيد العمل.")
    await client.run_until_disconnected()

if __name__ == '__main__':
    with client:
        client.loop.run_until_complete(main())
