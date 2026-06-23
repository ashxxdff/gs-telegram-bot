import os
import gspread
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message
from aiogram.filters import Command
from oauth2client.service_account import ServiceAccountCredentials
import asyncio

SHEET_ID = os.getenv("GOOGLE_SHEET_ID")
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)
sheet = client.open_by_key(SHEET_ID).sheet1

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(msg: Message):
    await msg.answer("Привет! Я твой GS-бот.\n/get — прочитать таблицу\n/add строка1;строка2 — добавить строку")

@dp.message(Command("get"))
async def get(msg: Message):
    records = sheet.get_all_records()
    text = "\n".join([str(r) for r in records[:5]]) or "Таблица пуста"
    await msg.answer(f"Последние записи:\n{text}")

@dp.message(Command("add"))
async def add(msg: Message):
    parts = msg.text.replace("/add", "").strip().split(";")
    sheet.append_row(parts)
    await msg.answer(f"Добавлено: {parts}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
