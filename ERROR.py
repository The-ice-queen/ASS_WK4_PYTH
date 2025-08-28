# Error Handling Lab

def read_file():
    file_name = input("Enter the file name: ")

    try:
        with open(file_name, 'r') as f:
            print("File content:\n")
            print(f.read())
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' does not exist.")
    except PermissionError:
        print(f"Error: You do not have permission to read '{file_name}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Example usage
read_file()