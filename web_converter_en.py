import os
import time
from PIL import Image

INPUT_DIR = "input"
OUTPUT_DIR = "output"


# -------------------- MODES --------------------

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
    print("\nINSTRUCTIONS:")
    print("1. Put images into 'input/' folder")
    print("2. Choose conversion mode")
    print("3. Output goes to 'output/' folder")
    print("4. You can clear folders anytime\n")


def show_modes():
    print("\nCONVERSION MODES:")
    for k, v in CONVERSION_MODES.items():
        print(f"{k} - {v[2]}")


# -------------------- FILE OPS --------------------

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
    print(f"Input cleared: {count} files")


def clear_output():
    count = 0
    for f in os.listdir(OUTPUT_DIR):
        try:
            os.remove(os.path.join(OUTPUT_DIR, f))
            count += 1
        except:
            pass
    print(f"Output cleared: {count} files")


# -------------------- CONVERSION CORE --------------------

def convert(mode_key):
    if mode_key not in CONVERSION_MODES:
        print("Invalid mode")
        return

    src_ext, dst_ext, label, pil_format = CONVERSION_MODES[mode_key]

    files = [
        f for f in os.listdir(INPUT_DIR)
        if f.lower().endswith(f".{src_ext}")
    ]

    if not files:
        print(f"No .{src_ext} files found in input")
        return

    total = len(files)
    success = 0
    failed = 0

    start = time.time()

    print(f"\nMode: {label}")
    print(f"Files: {total}\n")

    for i, filename in enumerate(files, start=1):
        in_path = os.path.join(INPUT_DIR, filename)
        out_name = os.path.splitext(filename)[0] + f".{dst_ext}"
        out_path = os.path.join(OUTPUT_DIR, out_name)

        try:
            with Image.open(in_path) as img:

                # preserve transparency logic
                if pil_format == "JPEG":
                    img = img.convert("RGB")

                img.save(out_path, pil_format, quality=95)

            success += 1

        except Exception as e:
            failed += 1
            print(f"\nError {filename}: {e}")

        print_progress(i, total, filename)

    duration = time.time() - start

    print("\n\n--- ANALYTICS ---")
    print(f"Total: {total}")
    print(f"Success: {success}")
    print(f"Failed: {failed}")
    print(f"Time: {duration:.2f}s")
    print(f"Speed: {total/duration:.2f} files/sec")


# -------------------- MENU --------------------

def menu():
    while True:
        print("\nACTIONS:")
        print("1 - convert")
        print("2 - clear input")
        print("3 - clear output")
        print("4 - help")
        print("5 - exit")

        choice = input("> ").strip()

        if choice == "1":
            show_modes()
            mode = input("Select mode: ").strip()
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
            print("Invalid input")


# -------------------- MAIN --------------------

def main():
    ensure_dirs()

    print("IMAGE CONVERTER (Pillow-based)")
    show_help()
    menu()


if __name__ == "__main__":
    main()