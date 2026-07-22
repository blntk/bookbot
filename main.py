import sys
from stats import get_num_words, get_chars_dict, chars_dict_to_sorted_list

def get_book_text(file_path: str) -> str:
    with open(file_path) as f:
        return f.read()

def print_report(file_path: str, num_words: int, chars_list: list[tuple[str, int]]) -> None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for char, count in chars_list:
        if char.isalpha():
            print(f"{char}: {count}")
    print("============= END ===============")

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_path = sys.argv[1]
    contents = get_book_text(file_path)
    num_words = get_num_words(contents)
    chars_list = chars_dict_to_sorted_list(get_chars_dict(contents))
    print_report(file_path, num_words, chars_list)

main()
