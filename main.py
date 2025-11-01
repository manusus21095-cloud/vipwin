import asyncio
import os
import random
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# Загрузка переменных окружения из .env файла
load_dotenv()

# --- КОНФИГУРАЦИЯ ---
BOT_TOKEN = os.getenv("BOT_TOKEN")
AFFILIATE_LINK = os.getenv("AFFILIATE_LINK")
PROMO_CODE = os.getenv("PROMO_CODE")
STRATEGY_LINK = os.getenv("STRATEGY_LINK")
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")

# Проверка наличия токена
if not BOT_TOKEN or BOT_TOKEN == "ВАШ_ТОКЕН_ОТ_BOTFATHER":
    print("ОШИБКА: Пожалуйста, замените 'ВАШ_ТОКЕН_ОТ_BOTFATHER' в файле .env на реальный токен.")
    exit()

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# --- КЛАВИАТУРЫ ---

# Главное меню
main_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🎁 Получить Промокод", callback_data="get_promo")],
    [InlineKeyboardButton(text="🚀 Получить Сигнал", callback_data="get_signal")],
    [InlineKeyboardButton(text="📚 Узнать Стратегию", callback_data="get_strategy")],
    [InlineKeyboardButton(text="❓ Поддержка", callback_data="get_support")]
])

# Кнопка для возврата в главное меню
back_to_menu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="⬅️ Главное меню", callback_data="main_menu")]
])

# --- ОБРАБОТЧИКИ КОМАНД И КОЛБЭКОВ ---

@dp.message(types.CommandStart())
async def command_start_handler(message: types.Message):
    """Обработчик команды /start"""
    welcome_text = (
        f"👋 Привет, {message.from_user.first_name}!\n\n"
        "Я — твой личный бот-помощник по игре **Aviator**.\n"
        "Я создан, чтобы давать тебе **эксклюзивные промокоды** и **рабочие сигналы** для максимального выигрыша!\n\n"
        "Выбери действие ниже:"
    )
    await message.answer(welcome_text, reply_markup=main_menu, parse_mode="Markdown")

@dp.callback_query(lambda c: c.data == 'main_menu')
async def process_main_menu_callback(callback_query: types.CallbackQuery):
    """Обработчик возврата в главное меню"""
    welcome_text = "Вы в главном меню. Выберите действие:"
    await bot.edit_message_text(
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id,
        text=welcome_text,
        reply_markup=main_menu
    )
    await callback_query.answer()

@dp.callback_query(lambda c: c.data == 'get_promo')
async def process_promo_callback(callback_query: types.CallbackQuery):
    """Обработчик выдачи промокода"""
    promo_text = (
        "🔥 **Твой эксклюзивный бонус!** 🔥\n\n"
        f"Твой личный промокод: `{PROMO_CODE}`\n\n"
        "Активируй его при регистрации, чтобы получить **бонус до 500%** на первый депозит!\n\n"
        f"➡️ [**Активировать и Зарегистрироваться**]({AFFILIATE_LINK})"
    )
    await bot.edit_message_text(
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id,
        text=promo_text,
        reply_markup=back_to_menu,
        parse_mode="Markdown",
        disable_web_page_preview=True
    )
    await callback_query.answer()

@dp.callback_query(lambda c: c.data == 'get_signal')
async def process_signal_callback(callback_query: types.CallbackQuery):
    """Обработчик имитации сигнала"""
    
    # 1. Сообщение об анализе
    await bot.edit_message_text(
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id,
        text="🔬 **Анализирую данные...** Пожалуйста, подождите 15 секунд. ⏳",
        reply_markup=None,
        parse_mode="Markdown"
    )
    await callback_query.answer()

    # 2. Имитация задержки
    await asyncio.sleep(15)

    # 3. Выдача рандомизированного сигнала
    multiplier = random.choice([1.5, 1.8, 2.0, 2.5, 3.0, 3.5])
    
    signal_text = (
        "✅ **СИГНАЛ ПОЛУЧЕН!** ✅\n\n"
        f"📈 **Рекомендуемый множитель:** **x{multiplier:.1f}**\n"
        "💰 **Рекомендуемая ставка:** 100 RUB\n\n"
        "❗️ **Внимание:** Сигнал действителен только для тех, кто активировал промокод!\n"
    )
    
    # Кнопка для быстрого перехода к промокоду
    signal_keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🎁 Активировать Промокод", callback_data="get_promo")],
        [InlineKeyboardButton(text="⬅️ Главное меню", callback_data="main_menu")]
    ])
    
    await bot.edit_message_text(
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id,
        text=signal_text,
        reply_markup=signal_keyboard,
        parse_mode="Markdown"
    )

@dp.callback_query(lambda c: c.data == 'get_strategy')
async def process_strategy_callback(callback_query: types.CallbackQuery):
    """Обработчик выдачи стратегии"""
    strategy_text = (
        "📚 **Рабочая Стратегия Aviator** 📚\n\n"
        "Мы используем модифицированную стратегию Мартингейла, которая позволяет добиться доходности до 89%.\n\n"
        "Для получения **полного описания стратегии** и всех нюансов перейдите на наш сайт:\n\n"
        f"➡️ [**Полная Стратегия на Сайте**]({STRATEGY_LINK})"
    )
    await bot.edit_message_text(
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id,
        text=strategy_text,
        reply_markup=back_to_menu,
        parse_mode="Markdown",
        disable_web_page_preview=True
    )
    await callback_query.answer()

@dp.callback_query(lambda c: c.data == 'get_support')
async def process_support_callback(callback_query: types.CallbackQuery):
    """Обработчик поддержки"""
    support_text = (
        "❓ **Служба Поддержки** ❓\n\n"
        "Если у вас возникли вопросы по активации промокода, стратегии или работе бота, вы можете связаться с администратором:\n\n"
        f"👤 **Администратор:** {ADMIN_USERNAME}"
    )
    await bot.edit_message_text(
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id,
        text=support_text,
        reply_markup=back_to_menu,
        parse_mode="Markdown"
    )
    await callback_query.answer()

# --- ЗАПУСК БОТА ---
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        print("Бот запущен. Ожидание входящих сообщений...")
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен вручную.")
    except Exception as e:
        print(f"Произошла ошибка при запуске бота: {e}")
