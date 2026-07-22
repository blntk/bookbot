def get_num_words(text: str) -> int:
    return len(text.split())

def get_chars_dict(text: str) -> dict[str, int]:
    chars_dict = {}
    for char in text:
        c = char.lower()
        if c in chars_dict:
            chars_dict[c] += 1
        else:
            chars_dict[c] = 1
    return chars_dict

def sort_on(t: tuple[str, int]) -> int:
    return t[1]

def chars_dict_to_sorted_list(chars_dict: dict[str, int]) -> list[tuple[str, int]]:
    chars_list = []
    for char in chars_dict:
        chars_list.append((char, chars_dict[char]))
    return sorted(chars_list, reverse=True, key=sort_on)
