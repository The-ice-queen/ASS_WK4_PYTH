# File Read and Write Challenge

def file_read_write(input_file, output_file):
    try:
        with open(input_file, 'r') as f:
            content = f.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        with open(output_file, 'w') as f:
            f.write(modified_content)

        print(f"Modified content has been written to '{output_file}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


# Example usage
file_read_write("input.txt", "output.txt")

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

