#!/bin/bash

# Скрипт развертывания Tiacher Bot на сервере
# Запускать с правами root или sudo

set -e

echo "🚀 Начинаем развертывание Tiacher Bot..."

# Обновление системы
echo "📦 Обновление системы..."
apt update && apt upgrade -y

# Установка необходимого ПО
echo "📦 Установка Python, pip, nginx..."
apt install -y python3 python3-pip python3-venv nginx certbot python3-certbot-nginx

# Создание пользователя для приложения
echo "👤 Создание пользователя tiacher..."
useradd -m -s /bin/bash tiacher || echo "Пользователь уже существует"

# Создание директорий
echo "📁 Создание директорий..."
mkdir -p /var/www/tiacher-bot
mkdir -p /var/log/tiacher-bot
chown -R tiacher:tiacher /var/www/tiacher-bot
chown -R tiacher:tiacher /var/log/tiacher-bot

echo "✅ Базовая настройка сервера завершена!"