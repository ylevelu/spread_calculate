import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = "8586930548:AAGH1A5a-7lg37bvCf0xR0WY52B5EAAvEdY"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

START_TEXT = (
    "Привет, пришли мне твх и обьем позиции в формате\n"
    "0.15 0.20 100'000\n"
    "и я пришлю тебе спред в % и твою прибыль\n\n"
    "Канал: @LBScalp"
)

# Обработчик команды /start
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    sent = await message.answer(START_TEXT)
    
    # Закрепляем сообщение (бот должен быть админом)
    try:
        await bot.pin_chat_message(
            chat_id=message.chat.id,
            message_id=sent.message_id,
            disable_notification=True
        )
    except Exception as e:
        print("Не удалось закрепить сообщение:", e)


# Обработчик любых сообщений с числами
@dp.message()
async def calc_handler(message: types.Message):
    try:
        # Убираем апострофы и меняем запятые на точки
        text = message.text.replace("'", "").replace(",", ".")
        price1, price2, volume = map(float, text.split())

        spread = (price1 - price2) / price2 * 100
        profit = (price1 - price2) * volume

        await message.answer(
            f"Спред - {spread:.2f}%\n"
            f"Рассчетная прибыль - {profit:.2f}$"
        )

    except Exception as e:
        await message.answer(
            "Неверный формат ❌\nПример:\n0.1 0.2 100000"
        )


async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())