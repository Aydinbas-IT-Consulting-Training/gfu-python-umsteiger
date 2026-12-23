import argparse
import sys
from pathlib import Path

from loguru import logger

from supportbot.answers import ANSWERS, UNKNOWN, answer, keywords
from supportbot.chat import GOODBYE, questions
from supportbot.sources import DictSource, FileSource, load_first
from supportbot.stats import UNANSWERED, count_keywords, find_keyword, logged_questions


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
    commands.add_parser("list", help="list all keywords")
    stats_parser = commands.add_parser("stats", help="count keywords in a chat log")
    stats_parser.add_argument("log", type=Path)
    stats_parser.add_argument(
        "--unanswered", action="store_true", help="list questions without an answer"
    )
    args = parser.parse_args()

    logger.remove()
    logger.add(sys.stderr, level="DEBUG" if args.debug else "INFO")
    answers = load_first([FileSource(args.file), DictSource(ANSWERS)])
    if args.command == "ask":
        print(answer(args.question, answers))
    elif args.command == "list":
        for keyword in keywords(answers):
            print(keyword)
    elif args.command == "stats":
        logged = list(logged_questions(args.log))
        for keyword, count in count_keywords(logged, answers).most_common():
            print(f"{count:3}  {keyword}")
        if args.unanswered:
            print()
            for question in logged:
                if find_keyword(question, answers) == UNANSWERED:
                    print(question)
    else:
        print(f"Frag mich etwas. Ende mit '{GOODBYE}'.")
        asked = 0
        unanswered = 0
        for question in questions(sys.stdin):
            reply = answer(question, answers)
            print(reply)
            asked += 1
            if reply == UNKNOWN:
                unanswered += 1
        print(f"{unanswered} von {asked} Fragen ohne Antwort")
