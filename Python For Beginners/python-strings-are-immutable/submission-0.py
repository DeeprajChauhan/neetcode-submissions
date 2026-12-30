def remove_fourth_character(word: str) -> str:
    #assume that lenght of string is greater than 4.
    if len(word) <= 4:
        print("Crieria not satisfied, still should have length more than 4.")  
    else:
        string1 = word[:3]   
        string2 = word[4:] 
        string3 = string1 + string2
        return  string3    


# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
