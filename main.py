"""Преобразовать цвет между HEX и RGB."""

import argparse
import re


def main() -> None:
    parser = argparse.ArgumentParser(description="Конвертер цветов HEX и RGB")
    commands = parser.add_subparsers(dest="command", required=True)

    hex_command = commands.add_parser("hex", help="перевести HEX в RGB")
    hex_command.add_argument("color", metavar="HEX")
    rgb_command = commands.add_parser("rgb", help="перевести RGB в HEX")
    rgb_command.add_argument("channels", type=int, nargs=3, metavar="КАНАЛ")

    args = parser.parse_args()
    if args.command == "hex":
        color = args.color.removeprefix("#")
        if not re.fullmatch(r"[0-9a-fA-F]{6}", color):
            parser.error("Укажите HEX-цвет из шести цифр, например #336699.")
        red, green, blue = (int(color[i:i + 2], 16) for i in (0, 2, 4))
        print(f"RGB({red}, {green}, {blue})")
    else:
        if any(not 0 <= channel <= 255 for channel in args.channels):
            parser.error("Каналы RGB должны быть от 0 до 255.")
        print("#" + "".join(f"{channel:02X}" for channel in args.channels))


if __name__ == "__main__":
    main()
