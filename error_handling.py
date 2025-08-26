# error_handling 

def read_file():
    filename = input("📂 Enter the filename you want to read: ")

    try:
        with open(filename, 'r') as f:
            print("\n✅ File content:\n")
            print(f.read())

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"⚠️ Error: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f"⚡ Unexpected error: {e}")


# Run program
read_file()
