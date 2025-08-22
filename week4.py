# Open the file in write mode and write a string
with open("research.pdf", "w") as file:
    file.write("This is a research paper.")

# Open the file in read mode and read its contents
with open("research.pdf", "r") as file:
    content = file.read()
    print("File content:", content)

print("File created, written, and read successfully.")

