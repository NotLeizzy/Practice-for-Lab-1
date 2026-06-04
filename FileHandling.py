import os
# r = read
# w = write
# a = append
# x = create

f = open("names.txt")
#print(f.read())
#print(f.read(3))
#print(f.readline())
#print(f.readline())

for line in f :
    print(line)
f.close()

try:
    f = open("lei.txt")
    print(f.read())
except FileNotFoundError:
    print("The file does not exist.")
finally:
    f.close()

#Append
f = open("names.txt", "a")
f.write("klee\n")
f.close()

f = open("names.txt")
print(f.read())
f.close()


#write
#Overwrite

f = open("names.txt", "w")
f.write("diluc")
f.close()

f = open("names.txt")
print(f.read())
f.close()

#Create new file

#for writing
f = open("newfile.txt", "w")
f.close()

#Creates a file that alr exists
if not os.path.exists("newfile.txt"):
    f = open("newfile.txt", "x")
    f.close()

#delete file
if os.path.exists("newfile.txt"):
    os.remove("newfile.txt")
else:
    print("The file does not exist.")

with open("names2.txt") as f:
    content = f.read()

with open("names.txt", "w") as f:
    f.write(content)

