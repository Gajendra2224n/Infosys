try:
    file = open('example.txt', 'r')
    content = file.read()
except FileNotFoundError:
    print("Error: File not found.")

except IOError:
    print("Error: An I/O error occurred.")
else:
    print("File read successfully.")
    print(content)

finally:
    #Ensure that the file is closed
    try:
        file.close()
    except NameError:
        print("Error: The file was never opened.")
    except Exception as e:
        print(f"Error: An unexpected error occurred - {e}")