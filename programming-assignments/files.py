# Write a program to read text file.

# 1. Reading and displaying the content of HW.txt
file1 = open("HW.txt", "r")
data = file1.read()
print("Content of HW.txt:")
print(data)
print()
file1.close()

# 2. Writing 'Python' into Blank.txt
file2 = open("Blank.txt", "w")
text_to_write = "Python"
file2.write(text_to_write)
print("Data written to Blank.txt successfully.")
print()
file2.close()

# 3. Reading first 11 characters from HW.txt
file3 = open("HW.txt", "r+")
print("First 11 characters from HW.txt:")
print(file3.readline(11))
print()
file3.close()


#Output:
# Content of HW.txt:
# Eren Yeager
# Mikasa Ackerman

# Data written to Blank.txt successfully.

# First 11 characters from HW.txt:
# Eren Yeager