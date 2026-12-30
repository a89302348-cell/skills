import asyncio
import random

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

TOKEN = "МҰНДА_ТОКЕНДІ_ҚОЙ"  # @BotFather берген токен

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Әр қолданушының дұрыс жауабы: {user_id: жауап}
answers = {}


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Сәлем! Мен математика ботымын 🤖\n/quiz деп жаз — есеп беремін.")


@dp.message(Command("quiz"))
async def quiz(message: Message):
    a = random.randint(2, 20)
    b = random.randint(2, 20)
    answers[message.from_user.id] = a * b
    await message.answer(f"{a} × {b} = ?")


@dp.message(F.text)
async def check(message: Message):
    user_id = message.from_user.id
    if user_id not in answers:
        await message.answer("Алдымен /quiz деп жаз 🙂")
        return

    correct = answers.pop(user_id)
    if message.text.strip() == str(correct):
        await message.answer("✅ Дұрыс! Тағы: /quiz")
    else:
        await message.answer(f"❌ Қате. Дұрыс жауап: {correct}\nТағы: /quiz")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
