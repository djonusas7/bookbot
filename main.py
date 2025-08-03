from stats import get_num_words, count_characters, sort_dict
import sys

def get_book_text(path):
    with open(path) as f:
        return f.read()


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    num_char = count_characters(text)
    sort = sort_dict(num_char)
    print("""
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------""")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for i in sort:
        key = list(i.keys())[0]
        value = i[list(i.keys())[0]]
        print(f"{key}: {value}")
    print("============= END ===============")

main()
