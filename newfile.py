from pyrogram import Client
import asyncio
import random

# بيانات وسام
api_id = 31607926
api_hash = "4142ceae3309ac85061f4ca52048e422"
TARGET = "@FP_2026"

app = Client("Wesam_Session", api_id=api_id, api_hash=api_hash)

# بنك الكلمات
v1 = ["أنتِ الحياة", "يا نبض روحي", "عشقكِ جنة", "وجودكِ عيد", "عيونكِ وطن", "يا أغلى ناسي"]
v2 = ["يسكن في وسط", "ينير كل زوايا", "يزهر في أعماق", "يعيد صياغة", "يرسم أجمل"]
v3 = ["قلبي", "وجداني", "أيامي القادمة", "عالمي الفاتن", "سنيني", "روحي"]

async def main():
    async with app:
        print("✅ تم الاتصال! جاري إرسال 200 عبارة...")
        sent = set()
        count = 1
        while count <= 200:
            msg = f"{random.choice(v1)} {random.choice(v2)} {random.choice(v3)}"
            if msg not in sent:
                sent.add(msg)
                try:
                    await app.send_message(TARGET, f"**{msg}** ❤️ | {count}")
                    print(f"🚀 أرسلت الرسالة رقم: {count}")
                    await asyncio.sleep(0.8) 
                    count += 1
                except Exception as e:
                    print(f"⚠️ خطأ: {e}")
                    await asyncio.sleep(2)
        print("🏁 انتهت المهمة بنجاح!")

if __name__ == "__main__":
    app.run(main())
