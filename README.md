# Google Sheets ↔ Telegram Bot

Telegram-бот для чтения и записи Google Таблиц.

## Возможности

- `/get` — вывести последние записи из таблицы
- `/add строка1;строка2` — добавить строку в таблицу

## Установка

```
pip install -r requirements.txt
```

Положить `credentials.json` от Google Service Account и запустить:

```
set GOOGLE_SHEET_ID=your_sheet_id
set TELEGRAM_BOT_TOKEN=your_token
python bot.py
```
