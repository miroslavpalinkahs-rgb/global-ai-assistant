import os
import openai
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

openai.api_key = OPENAI_API_KEY

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    await message.answer(
        "👋 Привіт! Я Global AI Assistant.\n"
        "Пиши будь-якою мовою — я відповім так само 🌍"
    )

@dp.message_handler()
async def chat(message: types.Message):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Відповідай мовою користувача"},
            {"role": "user", "content": message.text}
        ]
    )
    await message.answer(response.choices[0].message.content)

if __name__ == "__main__":
    executor.start_polling(dp)
