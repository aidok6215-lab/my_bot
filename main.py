import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command

TOKEN =  "8432827450:AAF04gGLvavCsmGEear_NNPwOGDFiUfSvSs"
ADMIN_ID = 1944947456

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Отправь мне сообщение (текст, фото, видео), и я передам его админу.")

@dp.message(F.from_user.id == ADMIN_ID, F.reply_to_message)
async def reply_to_user(message: types.Message):
    try:
        if message.reply_to_message.forward_from:
            user_id = message.reply_to_message.forward_from.id
            await bot.copy_message(chat_id=user_id, from_chat_id=ADMIN_ID, message_id=message.message_id)
            await message.answer("✅ Ответ отправлен пользователю!")
        else:
            await message.answer("❌ Не могу отправить ответ. Пользователь скрыл свой профиль настройками приватности.")
    except Exception as e:
        await message.answer(f"❌ Ошибка: {e}")

@dp.message()
async def forward_to_admin(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        try:
            await message.forward(chat_id=ADMIN_ID)
        except Exception as e:
            await bot.send_message(ADMIN_ID, f"Новое сообщение от ID {message.from_user.id}:")
            await message.copy_to(chat_id=ADMIN_ID)

        await message.answer("🚀 Ваше сообщение доставлено админу!")


async def main():
    print("Бот запущен и работает...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
