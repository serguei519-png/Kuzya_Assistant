#!/usr/bin/env python3
"""
Скрипт проверки созданной структуры проекта
"""

import os
from pathlib import Path

def verify_project_structure(base_path):
    """Проверка корректности созданной структуры проекта"""
    
    base_path = Path(base_path)
    
    if not base_path.exists():
        print("❌ Корневая директория проекта не найдена!")
        return False
    
    expected_dirs = [
        "app",
        "app/core", 
        "app/modules",
        "app/utils",
        "app/api",
        "app/web", 
        "app/voice",
        "app/ai",
        "data",
        "data/databases",
        "data/user_data",
        "data/models", 
        "data/audio",
        "data/images",
        "data/temp",
        "tests",
        "tests/unit",
        "tests/integration", 
        "tests/performance",
        "tests/test_data",
        "docs",
        "scripts", 
        "config",
        "logs",
        "cache",
        "backups",
        "temp"
    ]
    
    expected_files = [
        ".gitignore",
        "README.md", 
        "requirements.txt",
        "config/config.ini",
        ".env.example",
        "app/__init__.py",
        "app/core/__init__.py",
        "app/modules/__init__.py",
        "app/utils/__init__.py", 
        "app/api/__init__.py",
        "app/web/__init__.py",
        "app/voice/__init__.py",
        "app/ai/__init__.py",
        "tests/__init__.py",
        "tests/unit/__init__.py",
        "tests/integration/__init__.py",
        "tests/performance/__init__.py"
    ]
    
    print("🔍 Проверка структуры проекта...")
    print(f"📁 Путь: {base_path}")
    print("-" * 40)
    
    missing_dirs = []
    for dir_path in expected_dirs:
        full_path = base_path / dir_path
        if not full_path.exists():
            missing_dirs.append(dir_path)
        else:
            print(f"✅ Директория: {dir_path}")
    
    missing_files = []
    for file_path in expected_files:
        full_path = base_path / file_path
        if not full_path.exists():
            missing_files.append(file_path)
        else:
            print(f"✅ Файл: {file_path}")
    
    print("-" * 40)
    
    if missing_dirs:
        print("❌ Отсутствующие директории:")
        for dir in missing_dirs:
            print(f"   - {dir}")
    else:
        print("✅ Все директории созданы успешно!")
    
    if missing_files:
        print("❌ Отсутствующие файлы:")
        for file in missing_files:
            print(f"   - {file}")
    else:
        print("✅ Все файлы созданы успешно!")
    
    if not missing_dirs and not missing_files:
        print("\n🎉 Структура проекта создана корректно!")
        return True
    else:
        print("\n⚠️  Структура проекта требует доработки!")
        return False

if __name__ == "__main__":
    project_path = r"E:\Kuzya_Assistant"
    verify_project_structure(project_path)