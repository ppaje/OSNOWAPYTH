from bot import PythonLearningBot
import logging
import os
import sys

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def main():
    """Запуск бота"""
    token = os.getenv('BOT_TOKEN')
    if not token:
        logging.error("❌ BOT_TOKEN не установлен в переменных окружения!")
        sys.exit(1)
    
    try:
        bot = PythonLearningBot()
        logging.info("✅ Бот инициализирован успешно")
        logging.info("🤖 Бот запускается в режиме polling...")
        bot.run()
    except Exception as e:
        logging.error(f"❌ Ошибка при запуске бота: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
