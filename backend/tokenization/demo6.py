#Word level tokenization
text=input("Enter a sentence :" ) or "I love learning python"
print("Text :", text)
print("Length :", len(text))
tokens=text.split()
print("Tokens :",tokens)
print("Length of tokens :",len(tokens))
