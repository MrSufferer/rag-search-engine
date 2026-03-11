#!/usr/bin/env python3

import argparse
import json
import string

from nltk.stem import PorterStemmer

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    stemmer = PorterStemmer()

    match args.command:
        case "search":
            print(f"Searching for: {args.query}")

            try:
                with open("data/movies.json", "r") as f:
                    data = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError):
                print("Error: Could not load data/movies.json")
                return

            try:
                with open("data/stopwords.txt", "r") as f:
                    stop_words = f.read().splitlines()
            except FileNotFoundError:
                stop_words = []

            movies = data.get("movies", []) if isinstance(data, dict) else data

            query_tokens = [stemmer.stem(t) for t in tokenize(args.query) if t not in stop_words]
            results = [
                movie for movie in movies
                if isinstance(movie, dict) and any(
                    q_token in t_token
                    for q_token in query_tokens
                    for t_token in tokenize(movie.get("title", ""))
                    if t_token not in stop_words
                )
            ]

            for i, movie in enumerate(results[:5]):
                print(f"{i + 1}. {movie.get('title', 'Unknown')}")

        case _:
            parser.print_help()

def tokenize(text: str) -> list[str]:
    return text.lower().translate(str.maketrans('', '', string.punctuation)).split()

if __name__ == "__main__":
    main()