import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rag.retrieve import Retriever

def main():
    parser = argparse.ArgumentParser(description="Rechercher les passages du cours")
    parser.add_argument("question")
    parser.add_argument("tp", nargs="?")
    args = parser.parse_args()
    for h in Retriever().search(args.question, k=4, tp=args.tp):
        print(f"{h.score:.2f}  {h.tp:6s} {h.source} § {h.section}")

if __name__ == "__main__":
    main()
