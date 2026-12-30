import asyncio
import random

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

TOKEN = "МҰНДА_ТОКЕНДІ_ҚОЙ"  # @BotFather берген токен
CHANNEL = "@Ali_Khankz"  # бот есеп жіберетін канал

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ҰБТ сұрақтары. Әр сұрақта ДҰРЫС жауап әрқашан БІРІНШІ тұрады,
# бот жібергенде нұсқаларды өзі араластырады.
QUESTIONS = [
    {
        "q": "2x + 5 = 17. x неге тең?",
        "options": ["6", "7", "5", "11"],
        "explain": "2x = 17 − 5 = 12, x = 12 : 2 = 6",
    },
    {
        "q": "80-нің 25%-ы неге тең?",
        "options": ["20", "25", "16", "40"],
        "explain": "80 × 0,25 = 20",
    },
    {
        "q": "√144 = ?",
        "options": ["12", "14", "11", "72"],
        "explain": "12 × 12 = 144",
    },
    {
        "q": "Арифметикалық прогрессия: 3, 7, 11, ... Оныншы мүшесі?",
        "options": ["39", "43", "40", "35"],
        "explain": "a₁₀ = a₁ + 9d = 3 + 9 × 4 = 39",
    },
    {
        "q": "Үшбұрыштың екі бұрышы 50° және 60°. Үшінші бұрышы?",
        "options": ["70°", "80°", "60°", "90°"],
        "explain": "Бұрыштар қосындысы 180°: 180 − 50 − 60 = 70°",
    },
    {
        "q": "2⁵ = ?",
        "options": ["32", "10", "25", "64"],
        "explain": "2 × 2 × 2 × 2 × 2 = 32",
    },
    {
        "q": "Ұзындығы 6 см, ені 4 см тіктөртбұрыштың ауданы?",
        "options": ["24 см²", "20 см²", "10 см²", "48 см²"],
        "explain": "S = a × b = 6 × 4 = 24 см²",
    },
    {
        "q": "x² − 5x + 6 = 0 теңдеуінің түбірлері?",
        "options": ["2 және 3", "−2 және −3", "1 және 6", "−1 және 6"],
        "explain": "Виет теоремасы: x₁ + x₂ = 5, x₁ × x₂ = 6 → 2 және 3",
    },
    {
        "q": "Тауар 2000 тг. 10% жеңілдіктен кейінгі бағасы?",
        "options": ["1800 тг", "1900 тг", "1000 тг", "2200 тг"],
        "explain": "2000-нің 10%-ы = 200. 2000 − 200 = 1800 тг",
    },
    {
        "q": "log₂ 8 = ?",
        "options": ["3", "4", "2", "16"],
        "explain": "2³ = 8, сондықтан log₂ 8 = 3",
    },
    {
        "q": "sin 30° = ?",
        "options": ["1/2", "√3/2", "1", "√2/2"],
        "explain": "Есте сақта: sin 30° = 1/2, cos 60° = 1/2",
    },
    {
        "q": "Көлік 60 км/сағ жылдамдықпен 3 сағат жүрді. Қанша км жүрді?",
        "options": ["180 км", "120 км", "63 км", "200 км"],
        "explain": "S = v × t = 60 × 3 = 180 км",
    },
    {
        "q": "Қай сан 3-ке қалдықсыз бөлінеді?",
        "options": ["123", "124", "125", "121"],
        "explain": "Цифрлар қосындысы 3-ке бөлінсе: 1 + 2 + 3 = 6",
    },
    {
        "q": "Шеңбердің радиусы 5 см. Диаметрі?",
        "options": ["10 см", "5 см", "25 см", "15 см"],
        "explain": "d = 2r = 2 × 5 = 10 см",
    },
    {
        "q": "3/4 + 1/8 = ?",
        "options": ["7/8", "4/12", "1/2", "4/8"],
        "explain": "3/4 = 6/8, сонда 6/8 + 1/8 = 7/8",
    },
]


async def send_question(chat_id):
    item = random.choice(QUESTIONS)
    options = item["options"][:]  # көшірмесін аламыз
    correct = options[0]
    random.shuffle(options)

    await bot.send_poll(
        chat_id=chat_id,
        question=item["q"],
        options=options,
        type="quiz",
        correct_option_id=options.index(correct),
        explanation=item["explain"],
    )


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Сәлем! Мен ҰБТ-ға дайындайтын ботпын 📚\n/quiz деп жаз — сұрақ беремін.")


@dp.message(Command("quiz"))
async def quiz(message: Message):
    await send_question(message.chat.id)


FORMULAS = """📐 ТРИГОНОМЕТРИЯ: ЖАДЫНДА ҰСТАУ КЕСТЕСІ

1) sin²x + cos²x = 1
2) tg x = sin x / cos x

Синус: 0° 30° 45° 60° 90°
→ √0/2, √1/2, √2/2, √3/2, √4/2
(0-ден 4-ке дейін санап, астына √ және /2)

Косинус: кері ретпен (4-тен 0-ге дейін)

Қос бұрыш:
sin 2x = 2 sin x cos x
cos 2x = cos²x − sin²x

Күніне 3 мысал шешіңіз. Формуланы жаттаудың ең жақсы жолы осы 💪"""


@dp.message(Command("formulas"))
async def formulas(message: Message):
    await message.answer(FORMULAS)


@dp.message(F.text)
async def other(message: Message):
    await message.answer("Сұрақ алу үшін /quiz деп жаз 🙂")


async def post_to_channel():
    while True:
        await send_question(CHANNEL)
        await asyncio.sleep(24 * 60 * 60)  # 24 сағат күту


async def main():
    asyncio.create_task(post_to_channel())
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
