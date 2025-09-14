import os

def print_directory_contents(path='/python'):
    try:
        for item in os.listdir(path):
            print(item)
    except OSError as e:
        print(f"Error accessing {path}: {e}")

# Usage — prints contents of the current directory
print_directory_contents()
