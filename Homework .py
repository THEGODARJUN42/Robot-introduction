with open('Homework .txt', 'w') as file:
    file.write("And we are codingal we will teach you how to do coding and make applications that CHANGE THE WORLD")
file.close

with open('Homework .txt', 'r') as file:
    data = file.readlines()
    print("Words in this file are.....")
    for line in data:
        word = line.split()
        print (word)
file.close