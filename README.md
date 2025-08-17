# Vigenere Cipher Brute-Force Tool

This Python script analyzes a Vigenère cipher text and generates all possible pairs of plain text and key text that could produce the given cipher text, using brute-force enumeration.

## Features

- Accepts any uppercase cipher text.
- Uses standard English alphabet mappings (A=0, ..., Z=25).
- Finds all (plain letter, key letter) pairs for each cipher character.
- Calculates and displays the total number of possible combinations.
- Saves all combinations to a text file.
- Prints the first 10 combinations to the console.

## Usage

1. **Clone the repository**  
   ```sh
   git clone https://github.com/bharathhonakatti26/Vigenere-Cipher-Brute-Force-Tool.git
   ```

2. **Run the script**  
   ```sh
   python Vigenere_cipher.py
   ```
   Enter your cipher text when prompted (uppercase letters only).

3. **Output**  
   - All possible combinations are saved to `Combinations_<CIPHERTEXT>.txt`.
   - The first 10 combinations are printed in the terminal.

## Example

```
Enter cipher text (string): KHOOR

All possible combinations for cipher text 'KHOOR':
============================================================
Total possible combinations: 11881376
============================================================
All 11881376 combinations have been saved to 'Combinations_KHOOR.txt'

First 10 combinations:
Combination   1: Plain text = 'AAAAA', Key text = 'KHOOR'
Combination   2: Plain text = 'AAAAB', Key text = 'KHOOS'
...
```

## Limitations

- **Performance:** The script uses brute-force and may be slow or memory-intensive for long cipher texts.
- **Alphabet:** Only supports uppercase English letters (A-Z).

---

*Created