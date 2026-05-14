#!/usr/bin/env python3

import argparse
import sys
import time
from pathlib import Path
import shutil

DIAS_LIMITE = 30
SEGUNDOS_LIMITE = DIAS_LIMITE * 24 * 60 * 60

home = Path.home()
downloads = home / "Downloads"

extension_map = {
    home / "Images": (".jpg", ".jpeg", ".png", ".gif", ".webp"),
    home / "Videos": (".mp4", ".mkv", ".mov", ".avi"),
    home / "Books": (".pdf", ".epub", ".mobi", ".azw3"),
    home / "Music": (".mp3", ".wav", ".flac", ".ogg"),
}


def organize_downloads():
    for file_path in downloads.iterdir():
        if not file_path.is_file() or file_path.suffix.lower() in {
            ".crdownload",
            ".part",
            ".tmp",
        }:
            continue

        # Encontrar el target:
        target = None
        for dir, extensions in extension_map.items():
            if file_path.suffix.lower() in extensions:
                target = dir
                break

        if target:
            try:
                path = target / file_path.name
                # Si ya existe un archivo con ese nombre, le ponemos el famoso numerito archivo(n).txt
                counter = 1
                while path.exists():
                    path = target / f"{file_path.stem}_{counter}{file_path.suffix}"
                    counter += 1

                shutil.move(str(file_path), str(path))
                print(f"Moví {file_path.name} a {target}")

            except Exception as e:
                print(f"Error al mover {file_path.name}: {e}")


def old_files_cleanup():
    now = time.time()
    for file_path in downloads.iterdir():
        if not file_path.is_file() or file_path.suffix.lower() in {
            ".crdownload",
            ".part",
            ".tmp",
        }:
            continue

        file_age = now - file_path.stat().st_mtime

        if file_age > SEGUNDOS_LIMITE:
            decision = input(
                f"You haven't opened '{file_path.name}' in {DIAS_LIMITE} days. Do you want to delete it? (Y/n): "
            ).lower()

            if decision == "y" or decision == "":
                final_decision = input(
                    f"Are you reaaallly sure? '{file_path.name}' will be permanently deleted. (Y/n): "
                ).lower()
                if (
                    final_decision == "y"
                    or final_decision == ""
                    or final_decision == ""
                ):
                    file_path.unlink()
                    print(f"{file_path.name} deleted.")


def main():
    parser = argparse.ArgumentParser(
        description="A tool to manage ~/Downloads directory"
    )

    parser.add_argument("-o", "--organize", action="store_true", help="Organize files.")
    parser.add_argument("-c", "--clean", action="store_true", help="Old files cleanup")

    args = parser.parse_args()

    if not (args.organize or args.clean):
        parser.print_help()
        sys.exit(0)

    if not downloads.exists():
        print(f"Error: {downloads} doesn't exist.")
        sys.exit(1)

    if args.clean:
        old_files_cleanup()

    if args.organize:
        organize_downloads()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting...")
        sys.exit(0)
