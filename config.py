import os

# Конфигурация для production
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key-here')
    DEBUG = False
    TESTING = False

    # База данных
    DATABASE_PATH = os.environ.get('DATABASE_PATH', 'database/tests.db')

    # Telegram Bot
    BOT_TOKEN = os.environ.get('BOT_TOKEN', 'YOUR_BOT_TOKEN_HERE')

    # Flask
    HOST = os.environ.get('HOST', '0.0.0.0')
    PORT = int(os.environ.get('PORT', 5000))

    # Webhook для бота (опционально)
    WEBHOOK_URL = os.environ.get('WEBHOOK_URL', None)

class DevelopmentConfig(Config):
    DEBUG = True
    DATABASE_PATH = 'database/tests.db'

class ProductionConfig(Config):
    DEBUG = False
    # В production используем абсолютные пути
    DATABASE_PATH = '/var/www/teacher-bot/database/tests.db'

# Выбор конфигурации
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': ProductionConfig
}

def get_config():
    env = os.environ.get('FLASK_ENV', 'production')
    return config.get(env, config['default'])