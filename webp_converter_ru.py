import os
import time
from PIL import Image

INPUT_DIR = "input"
OUTPUT_DIR = "output"


# -------------------- РЕЖИМЫ --------------------

CONVERSION_MODES = {
    "1": ("webp", "jpg", "WEBP → JPEG", "JPEG"),
    "2": ("jpg", "webp", "JPEG → WEBP", "WEBP"),
    "3": ("png", "webp", "PNG → WEBP", "WEBP"),
    "4": ("webp", "png", "WEBP → PNG", "PNG"),
    "5": ("png", "jpg", "PNG → JPEG", "JPEG"),
    "6": ("jpg", "png", "JPEG → PNG", "PNG"),
}


# -------------------- UI --------------------

def print_progress(current, total, filename):
    percent = (current / total) * 100
    bar_len = 30
    filled = int(bar_len * current / total)
    bar = "█" * filled + "-" * (bar_len - filled)
    print(f"\r[{bar}] {percent:5.1f}%  {filename}", end="")


def show_help():
    print("\nИНСТРУКЦИЯ:")
    print("1. Помести изображения в папку input/")
    print("2. Выбери режим конвертации")
    print("3. Результат появится в output/")
    print("4. Можно очищать папки в меню\n")


def show_modes():
    print("\nРЕЖИМЫ КОНВЕРТАЦИИ:")
    for k, v in CONVERSION_MODES.items():
        print(f"{k} - {v[2]}")


# -------------------- ФАЙЛЫ --------------------

def ensure_dirs():
    for d in [INPUT_DIR, OUTPUT_DIR]:
        if not os.path.exists(d):
            os.makedirs(d)


def clear_input():
    count = 0
    for f in os.listdir(INPUT_DIR):
        try:
            os.remove(os.path.join(INPUT_DIR, f))
            count += 1
        except:
            pass
    print(f"Очищено input: {count} файлов")


def clear_output():
    count = 0
    for f in os.listdir(OUTPUT_DIR):
        try:
            os.remove(os.path.join(OUTPUT_DIR, f))
            count += 1
        except:
            pass
    print(f"Очищено output: {count} файлов")


# -------------------- КОНВЕРТАЦИЯ --------------------

def convert(mode_key):
    if mode_key not in CONVERSION_MODES:
        print("Неверный режим")
        return

    src_ext, dst_ext, label, pil_format = CONVERSION_MODES[mode_key]

    files = [
        f for f in os.listdir(INPUT_DIR)
        if f.lower().endswith(f".{src_ext}")
    ]

    if not files:
        print(f"Файлы .{src_ext} не найдены в input")
        return

    total = len(files)
    success = 0
    failed = 0

    start = time.time()

    print(f"\nРежим: {label}")
    print(f"Файлов: {total}\n")

    for i, filename in enumerate(files, start=1):
        in_path = os.path.join(INPUT_DIR, filename)

        out_name = os.path.splitext(filename)[0] + f".{dst_ext}"
        out_path = os.path.join(OUTPUT_DIR, out_name)

        try:
            with Image.open(in_path) as img:

                # важно: JPEG не поддерживает прозрачность
                if pil_format == "JPEG":
                    img = img.convert("RGB")

                img.save(out_path, pil_format, quality=95)

            success += 1

        except Exception as e:
            failed += 1
            print(f"\nОшибка {filename}: {e}")

        print_progress(i, total, filename)

    duration = time.time() - start

    print("\n\n----- АНАЛИТИКА -----")
    print(f"Всего файлов: {total}")
    print(f"Успешно: {success}")
    print(f"Ошибки: {failed}")
    print(f"Время: {duration:.2f} сек")
    print(f"Скорость: {total/duration:.2f} файлов/сек")


# -------------------- МЕНЮ --------------------

def menu():
    while True:
        print("\nДЕЙСТВИЯ:")
        print("1 - конвертация")
        print("2 - очистить input")
        print("3 - очистить output")
        print("4 - инструкция")
        print("5 - выход")

        choice = input("> ").strip()

        if choice == "1":
            show_modes()
            mode = input("Выбери режим: ").strip()
            convert(mode)

        elif choice == "2":
            clear_input()

        elif choice == "3":
            clear_output()

        elif choice == "4":
            show_help()

        elif choice == "5":
            break

        else:
            print("Неверный ввод")


# -------------------- MAIN --------------------

def main():
    ensure_dirs()

    print("КОНВЕРТЕР ИЗОБРАЖЕНИЙ (Pillow)")
    show_help()
    menu()


if __name__ == "__main__":
    main()