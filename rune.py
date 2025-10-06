import argparse
import os
from src.core.analyser import Analyser


def main():
    parser = argparse.ArgumentParser(description="Rune - Code Security Scanner")
    parser.add_argument(
        "path", help="Path to the project directory or file to be analyzed"
    )
    args = parser.parse_args()

    print(f"⚔️  Starting Rune scan on: {args.path}")

    if not os.path.exists(args.path):
        print(f"Error: The path '{args.path}' does not exist.")
        return

    analyser = Analyser(args.path)
    analyser.run()


if __name__ == "__main__":
    main()
