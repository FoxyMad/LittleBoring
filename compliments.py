import asyncio
import random
from aiogram.types import Message
from answers import answers
from aiogram import Bot, Dispatcher,types, Router, F
from aiogram.filters import Command, CommandStart
from main import get_holidays
from main import get_holiday
from secret_token import secret_token

async def main():
    bot = Bot(token=secret_token)
    dp = Dispatcher()
    dp.include_router(start_router)
    await dp.start_polling(bot)

start_router = Router()

@start_router.message (CommandStart())
async def start(message: Message):
    await  message.answer('Выбери команду для продолжения:\n'
                          '1. Праздник - скажу какой сегодня празник.\n'
                          '2. Праздники - выведу список праздников на сегодня.\n'
                          '3. Пофиг - выведу случайный праздник из списка на сегодня.')

@start_router.message(F.text.lower() == 'праздник')
@start_router.message(Command("holiday"))
async def one_holiday(message: types.Message):
  holiday = get_holiday()
  await message.answer(f"{random.choice(answers)}{holiday}")

@start_router.message(F.text.lower() == 'праздники')
@start_router.message(Command("holidays"))
async def list_of_holidays(message: types.Message):
  holidays = get_holidays()
  n = '\n'* 2
  await message.answer(f'{n.join(holidays)}')

@start_router.message(F.text.lower() == 'пофиг')
@start_router.message(Command("whatever"))
async def random_holiday(message:Message):
  holidays = get_holidays()
  await message.answer(f'{random.choice(answers)}{random.choice(holidays)}')


if __name__ == "__main__":
    asyncio.run(main())








