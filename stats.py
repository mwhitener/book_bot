def count_words(book_string):
    word_list = book_string.split()
    return len(word_list)

def count_chars(book_string):
    char_dict = {}
    lowered_string = book_string.lower()

    for char in lowered_string:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict

def sort_on(items):
    return items["num"]
    
def dict_sort(char_dict):
    char_list = []

    for k,v in char_dict.items():
        new_dict = {"char": k, "num": v}
        char_list.append(new_dict)
    
    char_list.sort(reverse=True, key=sort_on)
    return char_list