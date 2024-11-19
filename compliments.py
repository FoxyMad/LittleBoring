import asyncio

from aiogram import Bot, Dispatcher,types
from aiogram.filters import Command
from main import get_holidays
from main import get_holiday
from secret_token import secret_token

bot = Bot(token=secret_token)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Hello!")


async def main():
    await dp.start_polling(bot)

@dp.message(Command("holiday"))
async def go(message: types.Message):
  holiday = get_holiday()

  await message.answer(f"{holiday}")

@dp.message(Command("holidays"))
async def go(message: types.Message):
  holidays = get_holidays()

  await message.answer(f"{'\n'.join(holidays)}")


if __name__ == "__main__":
    asyncio.run(main())








