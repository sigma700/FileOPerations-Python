def read_and_modify_file():
    """
    Reads a file, modifies its content, and writes to a new file with error handling.
    """
    
  
    while True:
        try:
            filename = input("Enter the filename to read: ")
            
            # Try to open and read the file
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
            break  # Exit loop if file is successfully read
            
        except FileNotFoundError:
            print(f"Error: The file '{filename}' was not found. Please try again.")
        except PermissionError:
            print(f"Error: You don't have permission to read '{filename}'. Please try another file.")
        except UnicodeDecodeError:
            print(f"Error: Cannot decode the file '{filename}'. It might be a binary file.")
            return
        except IsADirectoryError:
            print(f"Error: '{filename}' is a directory, not a file. Please enter a filename.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}. Please try again.")

    modified_content = modify_content(content)
    

    while True:
        try:
            output_filename = input("Enter the output filename: ")
            
       
            try:
                with open(output_filename, 'r'):
                    overwrite = input(f"File '{output_filename}' already exists. Overwrite? (y/n): ").lower()
                    if overwrite != 'y':
                        continue
            except FileNotFoundError:
                pass  
            
           
            with open(output_filename, 'w', encoding='utf-8') as file:
                file.write(modified_content)
            
            print(f"Success! Modified content written to '{output_filename}'")
            break
            
        except PermissionError:
            print(f"Error: You don't have permission to write to '{output_filename}'. Please try another filename.")
        except Exception as e:
            print(f"An unexpected error occurred while writing: {e}. Please try again.")

def modify_content(content):
    """
    Modify the file content - this is where you can customize the transformation.
    """
 
    lines = content.split('\n')
    modified_lines = []
    
    for i, line in enumerate(lines, 1):
      
        modified_line = f"{i:3d}: {line.upper()}"
        modified_lines.append(modified_line)
    
    return '\n'.join(modified_lines)

def display_file_preview(content, max_lines=5):
    """
    Display a preview of the file content.
    """
    lines = content.split('\n')
    print("\nFile content preview (first few lines):")
    print("-" * 40)
    
    for i, line in enumerate(lines[:max_lines]):
        print(f"{i+1}: {line}")
    
    if len(lines) > max_lines:
        print(f"... and {len(lines) - max_lines} more lines")
    print("-" * 40)

def modify_content_simple(content):
    """Simple modification: just convert to uppercase"""
    return content.upper()

def modify_content_reverse(content):
    """Reverse the order of lines"""
    lines = content.split('\n')
    return '\n'.join(reversed(lines))

def modify_content_word_count(content):
    """Add word count to each line"""
    lines = content.split('\n')
    modified_lines = []
    
    for line in lines:
        word_count = len(line.split())
        modified_lines.append(f"{line} [Words: {word_count}]")
    
    return '\n'.join(modified_lines)


if __name__ == "__main__":
    print("File Modification Program")
    print("=" * 40)
    
    try:
        read_and_modify_file()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")