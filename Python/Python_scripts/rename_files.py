import os

# This funtion renames all files in the given folder using a consisten naming pattern
def rename_files_in_directory(directory, name_prefix="Teksti", file_extension=".txt"):
    try:
        files = os.listdir(directory) # Get all files in a directory

        for i, filename in enumerate(files):
            new_name = f"{name_prefix}_{i+1}{file_extension}" # Create a new name
            old_path = os.path.join(directory, filename)      # Full path to the original file
            new_path = os.path.join(directory, new_name)      # Full path to the new file
            os.rename(old_path, new_path)                     # Rename the file
            print(f"renamed: {filename} -> {new_name}")

    except FileNotFoundError:
        print("Directory not found. Please check the path.")

    except Exception as e:
        print(f"An error occurred: {e}")

# Main program block. Runs only when the script is executed directly
if __name__=="__main__":
    folder_path = r"C:\Users\attek\opiskelu\Python\tekstit"
    rename_files_in_directory(folder_path)

    print('\nAll files have been renamed')

