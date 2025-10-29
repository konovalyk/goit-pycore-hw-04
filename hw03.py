#!/usr/bin/env python3
"""
Скрипт для візуалізації структури директорії з кольоровим виведенням.
Використовує colorama для розрізнення директорій та файлів.
"""

import sys
import os
import argparse
from pathlib import Path
from colorama import init, Fore, Style

# Ініціалізація colorama для Windows
init(autoreset=True)

def print_directory_structure(path, prefix="", is_last=True, output_file=None, use_colors=True):
    """
    Рекурсивно виводить структуру директорії з кольорами (тільки для консолі).

    Args:
        path (Path): Шлях до поточної директорії/файлу
        prefix (str): Префікс для відступів
        is_last (bool): Чи є елемент останнім у списку
        output_file (file object): Файл для запису (якщо None - вивід у консоль)
        use_colors (bool): Чи використовувати кольори (False для файлів)
    """
    try:
        # Визначаємо символ для поточного елемента
        connector = "└── " if is_last else "├── "

        # Якщо це директорія
        if path.is_dir():
            if use_colors:
                line = f"{prefix}{connector}{Fore.BLUE}{path.name}{Style.RESET_ALL}"
            else:
                line = f"{prefix}{connector}{path.name}"
            print(line, file=output_file)
            # Отримуємо список вмісту директорії
            try:
                contents = sorted(path.iterdir())
            except PermissionError:
                if use_colors:
                    error_line = f"{prefix}{'    ' if is_last else '│   '}└── {Fore.RED}Немає доступу{Style.RESET_ALL}"
                else:
                    error_line = f"{prefix}{'    ' if is_last else '│   '}└── Немає доступу"
                print(error_line, file=output_file)
                return

            # Рекурсивно обробляємо вміст
            for i, item in enumerate(contents):
                is_last_item = (i == len(contents) - 1)
                extension = "    " if is_last else "│   "
                print_directory_structure(item, prefix + extension, is_last_item, output_file, use_colors)

        # Якщо це файл
        else:
            if use_colors:
                line = f"{prefix}{connector}{Fore.GREEN}{path.name}{Style.RESET_ALL}"
            else:
                line = f"{prefix}{connector}{path.name}"
            print(line, file=output_file)

    except Exception as e:
        if use_colors:
            error_line = f"{prefix}{connector}{Fore.RED}Помилка: {str(e)}{Style.RESET_ALL}"
        else:
            error_line = f"{prefix}{connector}Помилка: {str(e)}"
        print(error_line, file=output_file)

def main():
    """
    Головна функція скрипта.
    """
    parser = argparse.ArgumentParser(
        description="Візуалізація структури директорії з кольоровим виведенням"
    )

    parser.add_argument(
        'directory',
        help='Шлях до директорії для аналізу'
    )

    parser.add_argument(
        '-o', '--output',
        help='Файл для збереження результату (опціонально)',
        metavar='FILE'
    )

    args = parser.parse_args()

    # Отримуємо шлях з аргументів
    directory_path = Path(args.directory)

    # Перевірка існування шляху
    if not directory_path.exists():
        print(f"{Fore.RED}Помилка: Шлях '{directory_path}' не існує{Style.RESET_ALL}")
        sys.exit(1)

    # Перевірка, чи це директорія
    if not directory_path.is_dir():
        print(f"{Fore.RED}Помилка: '{directory_path}' не є директорією{Style.RESET_ALL}")
        sys.exit(1)

    # Підготовка файлу для виводу (якщо вказано)
    output_file = None
    if args.output:
        try:
            output_file = open(args.output, 'w', encoding='utf-8')
            print(f"Результат буде збережено у файл: {args.output}")
        except Exception as e:
            print(f"{Fore.RED}Помилка при відкритті файлу '{args.output}': {e}{Style.RESET_ALL}")
            sys.exit(1)

    try:
        # Виводимо заголовок
        header = f"Структура директорії: {directory_path}"
        if output_file:
            print(header, file=output_file)
            print(file=output_file)  # Додатковий рядок у файлі
        else:
            print(f"{Fore.CYAN}{header}{Style.RESET_ALL}")
            print()  # Додатковий рядок у консоль

        # Виводимо корінь директорії
        if output_file:
            print(directory_path.name, file=output_file)
        else:
            print(f"{Fore.BLUE}{directory_path.name}{Style.RESET_ALL}")

        # Отримуємо та виводимо вміст
        try:
            contents = sorted(directory_path.iterdir())
            for i, item in enumerate(contents):
                is_last = (i == len(contents) - 1)
                print_directory_structure(item, "", is_last, output_file, not bool(output_file))
        except PermissionError:
            if output_file:
                error_msg = "Немає доступу до директорії"
                print(error_msg, file=output_file)
            else:
                error_msg = f"{Fore.RED}Немає доступу до директорії{Style.RESET_ALL}"
                print(error_msg)

    finally:
        if output_file:
            output_file.close()
            print(f"{Fore.GREEN}Результат успішно збережено у файл '{args.output}'{Style.RESET_ALL}")

if __name__ == "__main__":
    main()