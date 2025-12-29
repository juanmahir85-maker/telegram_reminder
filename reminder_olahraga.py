import os
from datetime import datetime
from telegram import Bot

# Ambil dari ENV (AMAN)
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

if not BOT_TOKEN or not CHAT_ID:
    raise ValueError("BOT_TOKEN atau CHAT_ID belum diset")

bot = Bot(token=BOT_TOKEN)

jadwal = {
    "Monday": "🏃 Lari 15 menit",
    "Wednesday": "🏃 Lari 20 menit",
    "Friday": "🏸 Badminton",
    "Sunday": "🧘 Stretching / jalan santai",
}

def kirim_reminder():
    hari_ini = datetime.now().strftime("%A")
    if hari_ini in jadwal:
        pesan = f"Reminder hari ini:\n{jadwal[hari_ini]}"
    else:
        pesan = "Hari ini tidak ada jadwal olahraga."

    bot.send_message(chat_id=CHAT_ID, text=pesan)

kirim_reminder()
