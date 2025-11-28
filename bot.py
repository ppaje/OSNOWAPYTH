import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from python_console import PythonConsole
from security import SecurityManager

logging.basicConfig(level=logging.INFO)

class PythonLearningBot:
    def __init__(self):
        self.token = os.getenv('BOT_TOKEN')
        self.webhook_url = os.getenv('WEBHOOK_URL', '')
        self.port = int(os.getenv('PORT', 10000))
        
        if not self.token:
            raise ValueError("BOT_TOKEN не установлен!")
            
        self.application = Application.builder().token(self.token).build()
        self.consoles = {}
        self.security = SecurityManager()
        self.user_stats = {}
        
        self.setup_handlers()
        
    def setup_handlers(self):
        """Настройка обработчиков"""
        self.application.add_handler(CommandHandler("start", self.start))
        self.application.add_handler(CommandHandler("console", self.open_console))
        self.application.add_handler(CommandHandler("lessons", self.show_lessons))
        self.application.add_handler(CommandHandler("security", self.security_info))
        self.application.add_handler(CommandHandler("reset", self.reset_console))
        self.application.add_handler(CommandHandler("stats", self.show_stats))
        self.application.add_handler(CommandHandler("help", self.show_help))
        self.application.add_handler(CommandHandler("quiz", self.show_quiz))
        self.application.add_handler(CallbackQueryHandler(self.button_handler))
        self.application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
        self.application.add_error_handler(self.error_handler)

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Команда /start"""
        user = update.effective_user
        user_id = user.id
        
        if user_id not in self.user_stats:
            self.user_stats[user_id] = {"codes_executed": 0, "errors": 0, "lessons_learned": 0}
        
        welcome_text = f"""
🤖 *Привет, {user.first_name}!*

Добро пожаловать в *Python Learning Bot* – интерактивный бот для обучения Python!

📚 *Возможности:*
💻 `/console` – Интерактивная Python консоль
📖 `/lessons` – Уроки по Python
🛡️ `/security` – Информация о безопасности
📊 `/stats` – Ваша статистика
❓ `/help` – Справка
🎯 `/quiz` – Тест по Python

🚀 *Начните вводить Python код!*
        """
        await update.message.reply_text(welcome_text, parse_mode='Markdown')

    async def open_console(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Открыть консоль"""
        user_id = update.effective_user.id
        if user_id not in self.consoles:
            self.consoles[user_id] = PythonConsole()
        
        await update.message.reply_text(
            "💻 *Python консоль открыта!*\n\n"
            "Введите Python код для выполнения.\n"
            "Доступные модули: math, json, datetime, random\n"
            "Команды: /reset (сброс консоли), /help (справка)",
            parse_mode='Markdown'
        )

    async def show_lessons(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Показать уроки"""
        keyboard = [
            [InlineKeyboardButton("📚 Урок 1: Переменные", callback_data="lesson_1")],
            [InlineKeyboardButton("📚 Урок 2: Циклы", callback_data="lesson_2")],
            [InlineKeyboardButton("📚 Урок 3: Функции", callback_data="lesson_3")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text("📖 *Выберите урок:*", reply_markup=reply_markup, parse_mode='Markdown')

    async def show_help(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Справка"""
        help_text = """
📚 *Справка по Python Learning Bot*

*Команды:*
• `/start` – Главное меню
• `/console` – Открыть консоль
• `/lessons` – Уроки
• `/quiz` – Тест
• `/stats` – Статистика
• `/reset` – Сброс консоли
• `/security` – О безопасности

*Возможности консоли:*
✅ Выполнение Python кода
✅ Доступные модули: math, json, datetime, random
✅ Максимум 1000 символов кода
        """
        await update.message.reply_text(help_text, parse_mode='Markdown')

    async def show_stats(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Статистика"""
        user_id = update.effective_user.id
        stats = self.user_stats.get(user_id, {"codes_executed": 0, "errors": 0, "lessons_learned": 0})
        
        text = f"""
📊 *Ваша статистика:*
💻 Выполнено кода: {stats['codes_executed']}
❌ Ошибок: {stats['errors']}
📚 Пройдено уроков: {stats['lessons_learned']}
        """
        await update.message.reply_text(text, parse_mode='Markdown')

    async def security_info(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Информация о безопасности"""
        text = """
🛡️ *Система безопасности:*

*Запрещены:*
❌ os, sys, subprocess
❌ Удаление/изменение файлов
❌ Сетевые операции

*Разрешено:*
✅ math, json, datetime, random
✅ Работа с переменными
✅ Циклы и функции

*Ограничения:*
⏰ Максимум 5 секунд на выполнение
📏 Максимум 1000 символов кода
        """
        await update.message.reply_text(text, parse_mode='Markdown')

    async def reset_console(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Сброс консоли"""
        user_id = update.effective_user.id
        if user_id in self.consoles:
            msg = self.consoles[user_id].reset_console()
            await update.message.reply_text(msg)
        else:
            await update.message.reply_text("❌ Консоль не открыта. Используйте /console")

    async def show_quiz(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Тест"""
        keyboard = [
            [InlineKeyboardButton("❓ Вопрос 1", callback_data="quiz_1")],
            [InlineKeyboardButton("❓ Вопрос 2", callback_data="quiz_2")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text("🎯 *Тест по Python:*", reply_markup=reply_markup, parse_mode='Markdown')

    async def button_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик кнопок"""
        query = update.callback_query
        await query.answer()
        
        if query.data.startswith("lesson_"):
            await query.edit_message_text(text="📚 Урок загружен!")
        elif query.data.startswith("quiz_"):
            await query.edit_message_text(text="❓ Вопрос: Что выведет код: print(2**3)?")

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработка текстовых сообщений"""
        user_id = update.effective_user.id
        code = update.message.text
        
        if user_id not in self.consoles:
            await update.message.reply_text("Используйте /console для запуска кода")
            return
        
        result = self.consoles[user_id].execute(code)
        await update.message.reply_text(result, parse_mode='Markdown')

    async def error_handler(self, update: object, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик ошибок"""
        logging.error(msg="Exception while handling an update:", exc_info=context.error)

    def run(self):
        """Запуск бота"""
        self.application.run_polling()
