file = open("Codingal.txt","r")
counter = 0

content = file.read()

CoList = content.split("\n")

for i in CoList:
    if 1:
        counter += 1

print("This is a number of lines in the file")
print(counter)