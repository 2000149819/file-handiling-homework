file1 = open("file.txt", "r")
print(file1.read())
file1.close()

file2 = open("file.txt", "a")
file2.write("section:A")
file2.close()

file3 = open("file.txt", "w")
file3.write("Student Information is unavailible")
file3.close()