# Инструкция по развертыванию УчениЧОК на сервере

**Домен:** uchenichok.ru  
**Telegram Bot Token:** 8197207513:AAHYtjVS6LcfBytJ6n3LYbO5aTpgptXgpWw

## Предварительные требования

- Ubuntu/Debian сервер (рекомендуется Ubuntu 20.04+)
- Домен uchenichok.ru, указывающий на ваш сервер
- SSH доступ к серверу с правами sudo

## Шаг 1: Подготовка сервера

### Обновление системы
```bash
sudo apt update && sudo apt upgrade -y
```

### Установка необходимого ПО
```bash
sudo apt install -y python3 python3-pip python3-venv nginx certbot python3-certbot-nginx git
```

### Создание пользователя для приложения
```bash
sudo useradd -m -s /bin/bash teacher
sudo usermod -aG www-data teacher
```

### Создание директорий
```bash
sudo mkdir -p /var/www/teacher-bot
sudo mkdir -p /var/log/teacher-bot
sudo chown -R teacher:teacher /var/www/teacher-bot
sudo chown -R teacher:teacher /var/log/teacher-bot
```

## Шаг 2: Загрузка и настройка приложения

### Загрузка файлов проекта через GitHub
```bash
sudo -u teacher git clone <ваш-github-репозиторий> /var/www/teacher-bot
# Или если репозиторий приватный:
# sudo -u teacher git clone https://username:token@github.com/username/repo.git /var/www/teacher-bot
```

### Настройка виртуального окружения
```bash
sudo -u teacher bash
cd /var/www/teacher-bot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

### Настройка переменных окружения
Создайте файл `.env` в директории `/var/www/teacher-bot`:
```bash
SECRET_KEY=uchenichok-production-secret-key-2025
BOT_TOKEN=8197207513:AAHYtjVS6LcfBytJ6n3LYbO5aTpgptXgpWw
FLASK_ENV=production
```

## Шаг 3: Настройка базы данных

База данных SQLite будет автоматически создана при первом запуске приложения в директории `database/tests.db`.

## Шаг 4: Настройка systemd сервисов

### Копирование файлов сервисов
```bash
sudo cp /var/www/teacher-bot/systemd/teacher-web.service /etc/systemd/system/
sudo cp /var/www/teacher-bot/systemd/teacher-bot.service /etc/systemd/system/
```

### Запуск сервисов
```bash
sudo systemctl daemon-reload
sudo systemctl enable teacher-web
sudo systemctl enable teacher-bot
sudo systemctl start teacher-web
sudo systemctl start teacher-bot
```

### Проверка статуса
```bash
sudo systemctl status teacher-web
sudo systemctl status teacher-bot
```

## Шаг 5: Настройка Nginx

### Копирование конфигурации
```bash
sudo cp /var/www/teacher-bot/nginx/teacher-bot /etc/nginx/sites-available/teacher-bot
```

### Активация сайта
```bash
sudo ln -s /etc/nginx/sites-available/teacher-bot /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

## Шаг 6: Настройка SSL сертификата (Let's Encrypt)

```bash
sudo certbot --nginx -d uchenichok.ru -d www.uchenichok.ru
```

## Шаг 7: Настройка Telegram Mini App

1. Перейдите к [@BotFather](https://t.me/botfather) в Telegram
2. Выберите бота с токеном `8197207513:AAHYtjVS6LcfBytJ6n3LYbO5aTpgptXgpWw`
3. Используйте команду `/setmenubutton` для настройки кнопки меню
4. Установите URL: `https://uchenichok.ru`

## Шаг 8: Проверка развертывания

### Проверка веб-приложения
```bash
curl https://uchenichok.ru
```

### Проверка логов
```bash
sudo tail -f /var/log/teacher-bot/error.log
sudo journalctl -u teacher-web -f
sudo journalctl -u teacher-bot -f
```

### Проверка работы бота
Отправьте `/start` боту в Telegram.

## Обслуживание

### Обновление приложения
```bash
sudo -u teacher bash
cd /var/www/teacher-bot
# Загрузите новые файлы
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart teacher-web teacher-bot
```

### Резервное копирование
```bash
# База данных
cp /var/www/teacher-bot/database/tests.db /path/to/backup/

# Логи
tar -czf logs_backup.tar.gz /var/log/teacher-bot/
```

### Мониторинг
```bash
# Проверка использования ресурсов
sudo systemctl status teacher-web teacher-bot
sudo journalctl -u teacher-web --since today
sudo journalctl -u teacher-bot --since today
```

## Устранение неполадок

### Проблемы с веб-приложением
```bash
# Проверка сокета
ls -la /var/www/teacher-bot/teacher.sock

# Проверка логов
sudo tail -f /var/log/teacher-bot/error.log
sudo journalctl -u teacher-web -n 50
```

### Проблемы с ботом
```bash
# Проверка логов бота
sudo journalctl -u teacher-bot -n 50

# Проверка токена бота
curl "https://api.telegram.org/bot8197207513:AAHYtjVS6LcfBytJ6n3LYbO5aTpgptXgpWw/getMe"
```

### Проблемы с Nginx
```bash
# Тест конфигурации
sudo nginx -t

# Перезагрузка
sudo systemctl reload nginx
```

## Безопасность

1. **Firewall**: Настройте UFW для блокировки ненужных портов
2. **SSH**: Используйте ключи вместо паролей, отключите root login
3. **Обновления**: Регулярно обновляйте систему и зависимости
4. **Мониторинг**: Настройте мониторинг логов и ресурсов

## Контакты

При возникновении проблем проверьте логи и обратитесь к документации проекта.