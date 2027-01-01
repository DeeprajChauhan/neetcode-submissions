from typing import List

def contains_duplicate(words: List[str]) -> bool:
    a = len(words)
    my_set = set(words)
    b = len(my_set)
    if a != b:
        return True
    else:
        return False  

# do not modify code below this line
print(contains_duplicate(["hello", "world", "hello"]))
print(contains_duplicate(["hello", "world", "i", "am", "great"]))
print(contains_duplicate(["hello", "hello", "hello"]))
print(contains_duplicate(["Hello", "hellooo", "hello"]))
