try:
    source = input("Enter the source filename:\n")
    destination = input("Enter the destination filename:\n")
    src = open(source, "r")
    content = src.read()
    src.close()
    dst = open(destination, "w")
    dst.write(content)
    dst.close()
    print("File copied successfully.")
except FileNotFoundError:
    print("Error: Source file not found.")