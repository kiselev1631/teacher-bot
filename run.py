#!/usr/bin/env python3
"""
Скрипт для запуска Tiacher Bot с Mini App
Запускает одновременно бота и веб-сервер
"""

import asyncio
import threading
import subprocess
import sys
import os

def run_web_app():
    """Запуск Flask веб-приложения"""
    os.chdir('web')
    subprocess.run([sys.executable, 'app.py'])

def run_bot():
    """Запуск Telegram бота"""
    os.chdir('src')
    subprocess.run([sys.executable, 'bot.py'])

if __name__ == "__main__":
    print("🚀 Запуск Tiacher Bot с Mini App...")

    # Запускаем веб-приложение в отдельном потоке
    web_thread = threading.Thread(target=run_web_app, daemon=True)
    web_thread.start()

    print("🌐 Веб-приложение запущено на http://localhost:5000")
    print("🤖 Запуск Telegram бота...")

    # Запускаем бота в основном потоке
    run_bot()