txt=str(input("Enter a sentence: "))
char=str(input("Enter a character : "))
substring=str(input("Enter a substring : "))
re=str(input("Enter a string to replace: "))
re1=str(input("Enter a string to be replaced: "))

count=txt.count(char)
count1=txt.count(substring)
split=txt.split()



print("The number of times the character",char," appears in ",txt," is: ",count)
print("The number of times the substring",substring," appears in ",txt," is: ",count1)
print("The string after replacing",re1,"with",re,"is: ",txt.replace(re1,re))
print("spliting into idividual words: ",split)
print("the joined sentence is :","-".join(split))
print("The string after converting to title case is: ",txt.title())