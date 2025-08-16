def get_num_words(words):
    return len(words.split())

def count_characters_in_words(words):
    counted = {}

    for word in words:
        word = word.lower()
        if word not in counted:
            counted[word] = 1
        else:
            counted[word] += 1
    return counted

def sort_on(d):
    return d["num"]

def chars_dict_to_sorted_list(num_chars_dict):
    sorted_list = []
    for ch in num_chars_dict:
        sorted_list.append({"char": ch, "num": num_chars_dict[ch]})
    sorted_list.sort(key=sort_on, reverse=True)
    return sorted_list
