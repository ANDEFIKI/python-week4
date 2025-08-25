# Week 4 Assignment - File Read & Write Challenge

## 1. `create_text_file.py`
This script creates a new text file called `example.txt` and writes a sample line of text to it.

**Usage:**
```bash
python create_text_file.py
```
A file named `example.txt` will be created in the folder.

---

## 2. `file_read_write.py`
This script asks the user for a filename, reads its content, converts the text to uppercase, and writes the modified content to a new file prefixed with `output_`.

**Usage:**
```bash
python file_read_write.py
```
- Enter the filename you want to read when prompted.
- If the file exists, a new file (e.g., `output_filename.txt`) will be created with the modified content.
- If the file does not exist or cannot be read, an error message will be shown.

---

## Error Handling
The scripts include error handling for missing files and read/write issues, ensuring the program does not crash and provides helpful feedback.

---

## Requirements
- Python 3.x
- All scripts should be run from the assignment