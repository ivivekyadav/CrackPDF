# PDF Password Cracker

## ⚠️ Educational Purpose Only

**IMPORTANT DISCLAIMER**: This tool is created strictly for educational purposes and ethical security research. It is intended to help users understand password security concepts and recover passwords for their own legitimate PDF files.

**DO NOT USE THIS TOOL FOR:**
- Unauthorized access to files that don't belong to you
- Any illegal activities
- Breaking into systems or files without proper authorization
- Any malicious purposes

By using this software, you agree to use it responsibly and in accordance with all applicable laws and regulations.

## Description

This Python script implements a brute-force password cracking tool for password-protected PDF files. It systematically tries different password combinations using a character set of numbers and uppercase letters.

## Features

- Brute-force password attack on PDF files
- Configurable maximum password length
- Character set: 0-9, A-Z
- Error handling for various decryption scenarios
- Progress feedback during the cracking process

## Requirements

- Python 3.6+
- PyPDF2 library

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd cracking-file
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Update the `file_path` variable in `crackpdf.py` to point to your PDF file
2. Adjust the `max_length` parameter based on your needs (higher values take longer)
3. Run the script:

```bash
python crackpdf.py
```

## How It Works

The script uses a brute-force approach:
1. Generates all possible combinations of characters up to the specified length
2. Tries each combination as a password
3. Uses PyPDF2's decrypt method to test each password
4. Reports success when the correct password is found

## Performance Considerations

- **Time Complexity**: Exponential - O(n^m) where n is charset size and m is password length
- **Memory Usage**: Minimal - generates passwords on-the-fly
- **Recommended**: Start with shorter max_length values (3-5) for testing

## Limitations

- Only works with standard PDF encryption
- Character set is limited to numbers and uppercase letters
- Performance decreases exponentially with password length
- May not work with all PDF encryption methods

## Legal and Ethical Use

This tool should only be used on:
- Your own PDF files
- Files you have explicit permission to access
- Educational environments with proper authorization
- Security research with appropriate consent

## Contributing

This is an educational project. If you have suggestions for improvements or educational enhancements, feel free to contribute.

## License

This project is for educational purposes only. Use responsibly and ethically.

---

**Remember**: Always respect others' privacy and property. Use this tool only for legitimate purposes.
