# file_processor.py

try:
    # Open and read the input file
    with open("wawiradocuments.txt", 'r') as infile:
        content = infile.read()

    # Modify the content (convert to uppercase)
    modified_content = content.upper()

    # Write the modified content to a new file
    with open("wawira_modified.txt", 'w') as outfile:
        outfile.write(modified_content)

    print("✅ Success! Modified content written to wawira_modified.txt")

except FileNotFoundError:
    print("❌ Error: wawiradocuments.txt was not found. Make sure the file exists.")
except IOError:
    print("❌ Error: Something went wrong while reading or writing the file.")
