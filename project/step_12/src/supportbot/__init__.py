import argparse
import sys
from pathlib import Path

from loguru import logger

from supportbot.answers import ANSWERS, answer
from supportbot.chat import GOODBYE, questions
from supportbot.sources import DictSource, FileSource, load_first


def main() -> None:
    parser = argparse.ArgumentParser(prog="supportbot")
    parser.add_argument(
        "--file", type=Path, default=Path("answers.json"), help="answers as JSON"
    )
    parser.add_argument("--debug", action="store_true", help="log every answer")
    commands = parser.add_subparsers(dest="command", required=True)
    ask_parser = commands.add_parser("ask", help="answer one question")
    ask_parser.add_argument("question")
    commands.add_parser("chat", help=f"answer questions until '{GOODBYE}'")
    args = parser.parse_args()

    logger.remove()
    logger.add(sys.stderr, level="DEBUG" if args.debug else "INFO")
    answers = load_first([FileSource(args.file), DictSource(ANSWERS)])
    if args.command == "ask":
        print(answer(args.question, answers))
    else:
        print(f"Frag mich etwas. Ende mit '{GOODBYE}'.")
        for question in questions(sys.stdin):
            print(answer(question, answers))
