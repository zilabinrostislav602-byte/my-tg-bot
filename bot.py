import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "8991700948:AAG6FcRFp6tUwmEMUADskrsRQgoJOiiUqEY"
ADMIN_ID = 7530736191

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Главное меню
main_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🔒 Приватка", callback_data="privatka")],
    [InlineKeyboardButton(text="📢 Другие каналы", callback_data="channels")],
    [InlineKeyboardButton(text="📢 Реклама", callback_data="ads")]
])

# Меню Приватки
privatka_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="💰 Купить", callback_data="buy")],
    [InlineKeyboardButton(text="📞 Связаться с админом", callback_data="contact")],
    [InlineKeyboardButton(text="🔙 Назад", callback_data="back")]
])

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer_photo(
        photo="https://telegra.ph/file/твоя_картинка.jpg",  # Замени на свою ссылку с telegra.ph
        caption="✨ Добро пожаловать!\nВыбери действие:",
        reply_markup=main_kb
    )

@dp.callback_query(lambda c: c.data == "privatka")
async def show_privatka(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.edit_caption(
        caption="🔒 ПРИВАТКА\nЦена: 500₽\n\nНажми 'Купить' для оплаты",
        reply_markup=privatka_kb
    )

@dp.callback_query(lambda c: c.data == "back")
async def back(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.edit_caption(
        caption="✨ Главное меню:",
        reply_markup=main_kb
    )

@dp.callback_query(lambda c: c.data == "contact")
async def contact(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.answer("Напиши свой вопрос. Админ ответит.")

@dp.message()
async def forward(message: types.Message):
    await bot.send_message(ADMIN_ID, f"От {message.from_user.id}:\n{message.text}")
    await message.answer("✅ Сообщение отправлено админу.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())