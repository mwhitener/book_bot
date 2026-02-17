import sys
from stats import count_words, count_chars, sort_on, dict_sort

def get_book_txt(book):
    with open(book) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_contents = get_book_txt(sys.argv[1])
    num_words = count_words(file_contents)
    num_char = count_chars(file_contents)
    
#    print(num_char)
    sorted_list = dict_sort(num_char)
#    print(sorted_list)

    print("================== BOOKBOT ====================")
    print(f"Analyzing book found at {sys.argv[1]}")
    print("-------------- Word Count -----------------")
    print(f"Found {num_words} total words")
    print("-------------- Character Count -----------------")
    
    for item in sorted_list:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
    print("================== END ====================")
main()