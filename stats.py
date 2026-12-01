def count_book_words(file_contents: str) -> int:

    return len(file_contents.split())


def count_characters(file_contents: str) -> dict[str, int]:
    characters_dict = {}

    for char in file_contents.lower():
        characters_dict[char] = characters_dict.get(char, 0) + 1

    return characters_dict


def sort_on(count_return: tuple[str, int]) -> int:
    return count_return[1]


def chars_dict_to_sorted_list(characters_dict: dict[str, int]) -> list[tuple[str, int]]:
    return_list = []

    for character, count in characters_dict.items():
        return_list.append((character, count))

    return_list = sorted(return_list, reverse=True, key=sort_on)

    return return_list
