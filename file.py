# file_read_write.py

def modify_file(input_file, output_file):
    try:
        with open(input_file, 'r') as infile:
            content = infile.read()

        # Example modification: convert to uppercase
        modified_content = content.upper()

        with open(output_file, 'w') as outfile:
            outfile.write(modified_content)

        print(f"✅ File successfully modified and saved as '{output_file}'")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")
