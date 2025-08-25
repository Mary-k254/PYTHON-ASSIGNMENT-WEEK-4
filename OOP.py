def main():
    # Ask user for input file
    input_filename = input("Enter the name of the file to read: ")

    try:
        # Try opening the input file
        with open(input_filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Create output filename
        output_filename = "modified_" + input_filename

        # Write the modified content to a new file
        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"File successfully modified and saved as '{output_filename}'")

    except FileNotFoundError:
        print(" Error: The file does not exist.")
    except PermissionError:
        print(" Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f" An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
