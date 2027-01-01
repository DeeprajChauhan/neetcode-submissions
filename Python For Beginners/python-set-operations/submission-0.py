from typing import List

def count_unique_words(words: List[str]) -> int:
    my_set = set(words)
    no_duplicate_list = list(my_set)
    if no_duplicate_list is []:
        return 0
    else:
        return len(no_duplicate_list)    

# do not modify code below this line
print(count_unique_words(["hello", "world", "hello", "goodbye"]))
print(count_unique_words(["hello", "world", "i", "am", "world"]))
print(count_unique_words(["hello", "hello", "hello"]))
print(count_unique_words([]))
