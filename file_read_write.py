# Read from the original file
with open('ande.txt', 'r') as infile:
    content = infile.read()

# Modify the content (convert to uppercase)
modified_content = content.upper()

# Write to a new file
with open('ande.txt', 'w') as outfile:
    outfile.write(modified_content)