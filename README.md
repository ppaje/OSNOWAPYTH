# 🤖 Python Learning Bot for Telegram

Интерактивный Telegram бот для обучения Python с встроенной консолью, уроками и системой безопасности.

## 📦 Содержимое папки

```
porttpython/
├── app.py                 # Точка входа для запуска
├── bot.py                 # Основной класс бота
├── config.py              # Конфигурация
├── security.py            # Система безопасности
├── python_console.py      # Интерактивная консоль
├── requirements.txt       # Зависимости Python
├── runtime.txt            # Версия Python 3.11.5
├── render.yaml            # Конфиг для Render
├── .gitignore             # Git ignore файл
├── ИНСТРУКЦИЯ_ДЕПЛОЙ.md   # Подробная инструкция
└── README.md              # Этот файл
```

## ✨ Особенности

✅ **Интерактивная Python консоль** - выполняйте Python код直接  
✅ **Система безопасности** - защита от опасного кода  
✅ **Уроки и тесты** - обучающие материалы  
✅ **Статистика пользователей** - отслеживание прогресса  
✅ **24/7 работа на Render** - облачное развертывание  

## 🚀 Быстрый старт

### На iPhone/Safari:

1. **Загрузите на GitHub**
   - Создайте репозиторий `python-learning-bot-render`
   - Загрузите все 10 файлов (скопируйте из этой папки)

2. **Создайте Render сервис**
   - Откройте https://render.com
   - Подключите GitHub репозиторий
   - Добавьте BOT_TOKEN (из BotFather)
   - Deploy!

3. **Тестируйте**
   - Найдите бота в Telegram
   - Напишите `/start`
   - Готово! 🎉

## 📋 Команды бота

- `/start` - главное меню
- `/console` - Python консоль
- `/lessons` - уроки
- `/quiz` - тесты
- `/stats` - статистика
- `/help` - справка
- `/security` - информация о безопасности

## 🛡️ Система безопасности

**Разрешены:**
✅ math, json, datetime, random  
✅ Переменные и функции  
✅ Циклы и условия  

**Запрещены:**
❌ os, sys, subprocess  
❌ Операции с файлами  
❌ Сетевые операции  

## 📚 Файлы конфигурации

### requirements.txt
```
python-telegram-bot==21.1
python-dotenv==1.0.0
```

### render.yaml
```yaml
startCommand: python app.py
buildCommand: pip install -r requirements.txt
```

## 🆘 Поддержка

Проблемы при развертывании? Проверьте:
- ✅ Все файлы загружены на GitHub
- ✅ BOT_TOKEN добавлен в Render
- ✅ Start Command: `python app.py`
- ✅ Логи Render не показывают ошибок

Подробная инструкция в **ИНСТРУКЦИЯ_ДЕПЛОЙ.md**

---

**Версия:** 1.0  
**Автор:** Python Learning Bot Team  
**Лицензия:** MIT
