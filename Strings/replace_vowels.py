text= input("Enter the string: ")
vowels="AEIOUaeiou"
for char in text:
    if char in vowels:
        text=text.replace(char,"*")
print(text)
# text = input("Enter the string: ")
# vowels = "AEIOUaeiou"
# result = ''.join(['*' if char in vowels else char for char in text])
# print(result)
