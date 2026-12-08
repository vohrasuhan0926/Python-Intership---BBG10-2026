#4.

def read_file_safely(filename):
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        return "File not found. Please check the filename and try again."
    
print(read_file_safely("missing_notes.txt"))