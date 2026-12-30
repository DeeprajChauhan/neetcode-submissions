def say_goodbye(name: str, hour: int) -> str:
    #string1 = "Goodbye, {}. See you again at {} o'clock.".format(name, hour)
    #string1 = "Goodbye, {0}. See you again at {1} o'clock.".format(name, hour)
    string1 = f"Goodbye, {name}. See you again at {hour} o'clock."
    return string1


# do not modify below this line
print(say_goodbye("Bob", 12))
print(say_goodbye("Jane", 4))
print(say_goodbye("NeetCode", 9))
