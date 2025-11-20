#!/usr/bin/env python3
"""
Скрипт создания фундаментальной структуры проекта Kuzya_Assistant
"""

import os
import sys
from pathlib import Path

class ProjectCreator:
    def __init__(self, base_path):
        self.base_path = Path(base_path)
        self.project_name = "Kuzya_Assistant"
        
    def create_directory_structure(self):
        """Создание основной структуры директорий проекта"""
        
        directories = [
            "app",
            "data", 
            "tests",
            "docs",
            "scripts",
            "config",
            "logs",
            "cache",
            "backups",
            "temp",
        ]
        
        print("🚀 Начинаю создание структуры проекта...")
        print(f"📁 Корневая директория: {self.base_path}")
        
        self.base_path.mkdir(parents=True, exist_ok=True)
        print(f"✅ Создана корневая директория: {self.base_path}")
        
        for directory in directories:
            dir_path = self.base_path / directory
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"✅ Создана директория: {directory}")
            
        app_subdirs = [
            "core",
            "modules", 
            "utils",
            "api",
            "web",
            "voice",
            "ai",
        ]
        
        for subdir in app_subdirs:
            dir_path = self.base_path / "app" / subdir
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"✅ Создана поддиректория app/{subdir}")
            
        data_subdirs = [
            "databases",
            "user_data",
            "models",
            "audio",
            "images",
            "temp",
        ]
        
        for subdir in data_subdirs:
            dir_path = self.base_path / "data" / subdir
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"✅ Создана поддиректория data/{subdir}")
            
        test_subdirs = [
            "unit",
            "integration",
            "performance", 
            "test_data",
        ]
        
        for subdir in test_subdirs:
            dir_path = self.base_path / "tests" / subdir
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"✅ Создана поддиректория tests/{subdir}")
    
    def create_gitignore(self):
        """Создание файла .gitignore для Python проекта"""
        
        gitignore_content = "# Byte-compiled / optimized / DLL files\n"
        gitignore_content += "__pycache__/\n"
        gitignore_content += "*.py[cod]\n"
        gitignore_content += "*$py.class\n\n"
        gitignore_content += "# C extensions\n"
        gitignore_content += "*.so\n\n"
        gitignore_content += "# Distribution / packaging\n"
        gitignore_content += ".Python\n"
        gitignore_content += "build/\n"
        gitignore_content += "develop-eggs/\n"
        gitignore_content += "dist/\n"
        gitignore_content += "downloads/\n"
        gitignore_content += "eggs/\n"
        gitignore_content += ".eggs/\n"
        gitignore_content += "lib/\n"
        gitignore_content += "lib64/\n"
        gitignore_content += "parts/\n"
        gitignore_content += "sdist/\n"
        gitignore_content += "var/\n"
        gitignore_content += "wheels/\n"
        gitignore_content += "pip-wheel-metadata/\n"
        gitignore_content += "share/python-wheels/\n"
        gitignore_content += "*.egg-info/\n"
        gitignore_content += ".installed.cfg\n"
        gitignore_content += "*.egg\n"
        gitignore_content += "MANIFEST\n\n"
        gitignore_content += "# PyInstaller\n"
        gitignore_content += "*.manifest\n"
        gitignore_content += "*.spec\n\n"
        gitignore_content += "# Installer logs\n"
        gitignore_content += "pip-log.txt\n"
        gitignore_content += "pip-delete-this-directory.txt\n\n"
        gitignore_content += "# Unit test / coverage reports\n"
        gitignore_content += "htmlcov/\n"
        gitignore_content += ".tox/\n"
        gitignore_content += ".nox/\n"
        gitignore_content += ".coverage\n"
        gitignore_content += ".coverage.*\n"
        gitignore_content += ".cache\n"
        gitignore_content += "nosetests.xml\n"
        gitignore_content += "coverage.xml\n"
        gitignore_content += "*.cover\n"
        gitignore_content += "*.py,cover\n"
        gitignore_content += ".hypothesis/\n"
        gitignore_content += ".pytest_cache/\n\n"
        gitignore_content += "# Translations\n"
        gitignore_content += "*.mo\n"
        gitignore_content += "*.pot\n\n"
        gitignore_content += "# Django stuff:\n"
        gitignore_content += "*.log\n"
        gitignore_content += "local_settings.py\n"
        gitignore_content += "db.sqlite3\n"
        gitignore_content += "db.sqlite3-journal\n\n"
        gitignore_content += "# Flask stuff:\n"
        gitignore_content += "instance/\n"
        gitignore_content += ".webassets-cache\n\n"
        gitignore_content += "# Scrapy stuff:\n"
        gitignore_content += ".scrapy\n\n"
        gitignore_content += "# Sphinx documentation\n"
        gitignore_content += "docs/_build/\n\n"
        gitignore_content += "# PyBuilder\n"
        gitignore_content += "target/\n\n"
        gitignore_content += "# Jupyter Notebook\n"
        gitignore_content += ".ipynb_checkpoints\n\n"
        gitignore_content += "# IPython\n"
        gitignore_content += "profile_default/\n"
        gitignore_content += "ipython_config.py\n\n"
        gitignore_content += "# pyenv\n"
        gitignore_content += ".python-version\n\n"
        gitignore_content += "# PEP 582\n"
        gitignore_content += "__pypackages__/\n\n"
        gitignore_content += "# Celery stuff\n"
        gitignore_content += "celerybeat-schedule\n"
        gitignore_content += "celerybeat.pid\n\n"
        gitignore_content += "# SageMath parsed files\n"
        gitignore_content += "*.sage.py\n\n"
        gitignore_content += "# Environments\n"
        gitignore_content += ".env\n"
        gitignore_content += ".venv\n"
        gitignore_content += "env/\n"
        gitignore_content += "venv/\n"
        gitignore_content += "ENV/\n"
        gitignore_content += "env.bak/\n"
        gitignore_content += "venv.bak/\n\n"
        gitignore_content += "# Spyder project settings\n"
        gitignore_content += ".spyderproject\n"
        gitignore_content += ".spyproject\n\n"
        gitignore_content += "# Rope project settings\n"
        gitignore_content += ".ropeproject\n\n"
        gitignore_content += "# mkdocs documentation\n"
        gitignore_content += "/site\n\n"
        gitignore_content += "# mypy\n"
        gitignore_content += ".mypy_cache/\n"
        gitignore_content += ".dmypy.json\n"
        gitignore_content += "dmypy.json\n\n"
        gitignore_content += "# Pyre type checker\n"
        gitignore_content += ".pyre/\n\n"
        gitignore_content += "# pytype static type checker\n"
        gitignore_content += ".pytype/\n\n"
        gitignore_content += "# Cython debug symbols\n"
        gitignore_content += "cython_debug/\n\n"
        gitignore_content += "# Operating System\n"
        gitignore_content += ".DS_Store\n"
        gitignore_content += ".DS_Store?\n"
        gitignore_content += "._*\n"
        gitignore_content += ".Spotlight-V100\n"
        gitignore_content += ".Trashes\n"
        gitignore_content += "ehthumbs.db\n"
        gitignore_content += "Thumbs.db\n\n"
        gitignore_content += "# Project specific\n"
        gitignore_content += "/data/databases/*.db\n"
        gitignore_content += "/data/databases/*.db-journal\n"
        gitignore_content += "/data/user_data/\n"
        gitignore_content += "/data/temp/\n"
        gitignore_content += "/data/audio/\n"
        gitignore_content += "/data/images/\n"
        gitignore_content += "/logs/\n"
        gitignore_content += "/cache/\n"
        gitignore_content += "/backups/\n"
        gitignore_content += "/temp/\n"
        gitignore_content += "*.log\n"
        gitignore_content += "*.tmp\n"
        gitignore_content += "*.temp\n"

        gitignore_path = self.base_path / ".gitignore"
        with open(gitignore_path, 'w', encoding='utf-8') as f:
            f.write(gitignore_content)
        print("✅ Создан файл .gitignore")
    
    def create_readme(self):
        """Создание базового README файла"""
        
        project_name = self.project_name
        base_path_name = self.base_path.name
        
        readme_content = "# " + project_name + "\n\n"
        readme_content += "Персональный голосовой ассистент с искусственным интеллектом.\n\n"
        readme_content += "## 🎯 Описание проекта\n\n"
        readme_content += project_name + " - это интеллектуальный голосовой ассистент, разработанный для помощи в повседневных задачах, \n"
        readme_content += "управлении устройствами и предоставлении информации с использованием современных технологий ИИ.\n\n"
        readme_content += "## 📁 Структура проекта\n\n"
        readme_content += "```\n"
        readme_content += base_path_name + "/\n"
        readme_content += "├── app/              # Основной код приложения\n"
        readme_content += "│   ├── core/         # Ядро приложения\n"
        readme_content += "│   ├── modules/      # Модули ассистента\n"
        readme_content += "│   ├── utils/        # Вспомогательные утилиты\n"
        readme_content += "│   ├── api/          # API интерфейсы\n"
        readme_content += "│   ├── web/          # Web интерфейс\n"
        readme_content += "│   ├── voice/        # Голосовые функции\n"
        readme_content += "│   └── ai/           # ИИ компоненты\n"
        readme_content += "├── data/             # Базы данных и пользовательские данные\n"
        readme_content += "│   ├── databases/    # Файлы баз данных\n"
        readme_content += "│   ├── user_data/    # Пользовательские данные\n"
        readme_content += "│   ├── models/       # Модели машинного обучения\n"
        readme_content += "│   ├── audio/        # Аудио файлы\n"
        readme_content += "│   ├── images/       # Изображения\n"
        readme_content += "│   └── temp/         # Временные данные\n"
        readme_content += "├── tests/            # Тесты\n"
        readme_content += "│   ├── unit/         # Юнит-тесты\n"
        readme_content += "│   ├── integration/  # Интеграционные тесты\n"
        readme_content += "│   ├── performance/  # Тесты производительности\n"
        readme_content += "│   └── test_data/    # Тестовые данные\n"
        readme_content += "├── docs/             # Документация\n"
        readme_content += "├── scripts/          # Скрипты управления\n"
        readme_content += "├── config/           # Конфигурационные файлы\n"
        readme_content += "├── logs/             # Логи приложения\n"
        readme_content += "├── cache/            # Кэш данных\n"
        readme_content += "├── backups/          # Резервные копии\n"
        readme_content += "└── temp/             # Временные файлы\n"
        readme_content += "```\n\n"
        readme_content += "## 🚀 Быстрый старт\n\n"
        readme_content += "Инструкции по установке и запуску будут добавлены позже.\n\n"
        readme_content += "## 📝 Лицензия\n\n"
        readme_content += "[Указать лицензию]\n"

        readme_path = self.base_path / "README.md"
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(readme_content)
        print("✅ Создан файл README.md")
    
    def create_requirements(self):
        """Создание базового файла requirements.txt"""
        
        requirements_content = "# Основные зависимости\n"
        requirements_content += "python>=3.8\n\n"
        requirements_content += "# AI и машинное обучение\n"
        requirements_content += "torch>=1.9.0\n"
        requirements_content += "transformers>=4.21.0\n"
        requirements_content += "numpy>=1.21.0\n"
        requirements_content += "pandas>=1.3.0\n"
        requirements_content += "scikit-learn>=1.0.0\n\n"
        requirements_content += "# Обработка аудио\n"
        requirements_content += "pyaudio>=0.2.11\n"
        requirements_content += "speechrecognition>=3.8.1\n"
        requirements_content += "pyttsx3>=2.90\n"
        requirements_content += "gtts>=2.2.3\n\n"
        requirements_content += "# Web и API\n"
        requirements_content += "fastapi>=0.68.0\n"
        requirements_content += "uvicorn>=0.15.0\n"
        requirements_content += "requests>=2.25.0\n"
        requirements_content += "aiohttp>=3.8.0\n\n"
        requirements_content += "# Утилиты\n"
        requirements_content += "python-dotenv>=0.19.0\n"
        requirements_content += "click>=8.0.0\n"
        requirements_content += "colorama>=0.4.4\n"
        requirements_content += "tqdm>=4.62.0\n\n"
        requirements_content += "# Базы данных\n"
        requirements_content += "sqlalchemy>=1.4.0\n"
        requirements_content += "alembic>=1.7.0\n\n"
        requirements_content += "# Тестирование\n"
        requirements_content += "pytest>=6.2.0\n"
        requirements_content += "pytest-asyncio>=0.15.0\n"
        requirements_content += "pytest-cov>=2.12.0\n"

        requirements_path = self.base_path / "requirements.txt"
        with open(requirements_path, 'w', encoding='utf-8') as f:
            f.write(requirements_content)
        print("✅ Создан файл requirements.txt")
    
    def create_basic_config(self):
        """Создание базовых конфигурационных файлов"""
        
        config_content = "[app]\n"
        config_content += "name = Kuzya_Assistant\n"
        config_content += "version = 0.1.0\n"
        config_content += "description = Персональный голосовой ассистент с ИИ\n"
        config_content += "debug = true\n\n"
        config_content += "[paths]\n"
        config_content += "data_dir = ./data\n"
        config_content += "logs_dir = ./logs\n"
        config_content += "cache_dir = ./cache\n"
        config_content += "temp_dir = ./temp\n\n"
        config_content += "[ai]\n"
        config_content += "model_path = ./data/models\n"
        config_content += "max_tokens = 1000\n"
        config_content += "temperature = 0.7\n\n"
        config_content += "[voice]\n"
        config_content += "sample_rate = 16000\n"
        config_content += "channels = 1\n"
        config_content += "voice_enabled = true\n"

        config_path = self.base_path / "config" / "config.ini"
        with open(config_path, 'w', encoding='utf-8') as f:
            f.write(config_content)
        print("✅ Создан файл config/config.ini")
        
        env_content = "# Настройки приложения\n"
        env_content += "APP_NAME=Kuzya_Assistant\n"
        env_content += "APP_VERSION=0.1.0\n"
        env_content += "DEBUG=True\n\n"
        env_content += "# Пути к данным\n"
        env_content += "DATA_PATH=./data\n"
        env_content += "LOG_PATH=./logs\n\n"
        env_content += "# Настройки AI\n"
        env_content += "AI_MODEL_PATH=./data/models\n"
        env_content += "AI_MAX_TOKENS=1000\n\n"
        env_content += "# Настройки голоса\n"
        env_content += "VOICE_ENABLED=true\n"
        env_content += "SAMPLE_RATE=16000\n\n"
        env_content += "# API Keys (заполнить позже)\n"
        env_content += "OPENAI_API_KEY=your_openai_api_key_here\n"
        env_content += "GOOGLE_API_KEY=your_google_api_key_here\n"

        env_path = self.base_path / ".env.example"
        with open(env_path, 'w', encoding='utf-8') as f:
            f.write(env_content)
        print("✅ Создан файл .env.example")
    
    def create_init_files(self):
        """Создание __init__.py файлов для Python пакетов"""
        
        init_dirs = [
            self.base_path / "app",
            self.base_path / "app" / "core",
            self.base_path / "app" / "modules", 
            self.base_path / "app" / "utils",
            self.base_path / "app" / "api",
            self.base_path / "app" / "web",
            self.base_path / "app" / "voice",
            self.base_path / "app" / "ai",
            self.base_path / "tests",
            self.base_path / "tests" / "unit",
            self.base_path / "tests" / "integration",
            self.base_path / "tests" / "performance",
        ]
        
        for init_dir in init_dirs:
            if init_dir.exists():
                init_file = init_dir / "__init__.py"
                init_file.write_text('"""Package initialization."""\n\n__version__ = "0.1.0"\n')
                print(f"✅ Создан __init__.py в {init_dir.relative_to(self.base_path)}")
    
    def run(self):
        """Основной метод создания проекта"""
        
        try:
            print(f"🏗️  Начинаю создание проекта {self.project_name}")
            print("=" * 50)
            
            self.create_directory_structure()
            print("-" * 30)
            
            self.create_gitignore()
            self.create_readme()
            self.create_requirements()
            self.create_basic_config()
            self.create_init_files()
            print("-" * 30)
            
            print("🎉 Проект успешно создан!")
            print(f"📁 Расположение: {self.base_path}")
            print("\n📋 Следующие шаги:")
            print("1. Установите зависимости: pip install -r requirements.txt")
            print("2. Настройте конфигурационные файлы в папке config/")
            print("3. Скопируйте .env.example в .env и настройте переменные окружения")
            print("4. Начните разработку в папке app/")
            
        except Exception as e:
            print(f"❌ Ошибка при создании проекта: {e}")
            sys.exit(1)

def main():
    project_path = r"E:\Kuzya_Assistant"
    creator = ProjectCreator(project_path)
    creator.run()

if __name__ == "__main__":
    main()