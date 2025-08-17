plain_letter_to_value = {
    'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6, 'H': 7, 'I': 8, 'J': 9,
    'K': 10, 'L': 11, 'M': 12, 'N': 13, 'O': 14, 'P': 15, 'Q': 16, 'R': 17, 'S': 18,
    'T': 19, 'U': 20, 'V': 21, 'W': 22, 'X': 23, 'Y': 24, 'Z': 25
}

key_letter_to_value = {
    'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6, 'H': 7, 'I': 8, 'J': 9,
    'K': 10, 'L': 11, 'M': 12, 'N': 13, 'O': 14, 'P': 15, 'Q': 16, 'R': 17, 'S': 18,
    'T': 19, 'U': 20, 'V': 21, 'W': 22, 'X': 23, 'Y': 24, 'Z': 25
}

Cipher_text = input("Enter cipher text (string): ").upper()

all_valid_pairs = []
for idx, cipher_char in enumerate(Cipher_text):
    if cipher_char not in plain_letter_to_value:
        print(f"Character '{cipher_char}' at position {idx} not found in alphabet.")
        continue

    cipher_value = plain_letter_to_value[cipher_char]
    valid_pairs = []
    
    for plain_letter, plain_value in plain_letter_to_value.items():
        for key_letter, key_value in key_letter_to_value.items():
            if (plain_value + key_value) % 26 == cipher_value:
                valid_pairs.append((plain_letter, key_letter))
    
    all_valid_pairs.append(valid_pairs)

if len(all_valid_pairs) == len(Cipher_text):
    print(f"\nAll possible combinations for cipher text '{Cipher_text}':")
    print("=" * 60)
    
    total_combinations = 1
    for pairs in all_valid_pairs:
        total_combinations *= len(pairs)
    
    print(f"Total possible combinations: {total_combinations}")
    print("=" * 60)
    
    def generate_combinations(all_pairs, current_combination=[], position=0):
        if position == len(all_pairs):
            plain_text = ""
            key_text = ""
            for plain_letter, key_letter in current_combination:
                plain_text += plain_letter
                key_text += key_letter
            return [(plain_text, key_text)]
        
        results = []
        for pair in all_pairs[position]:
            results.extend(generate_combinations(all_pairs, current_combination + [pair], position + 1))
        return results
    
    all_combinations = generate_combinations(all_valid_pairs)
    
    filename = f"Combinations_{Cipher_text}.txt"
    
    with open(filename, "w") as f:
        f.write(f"All possible combinations for cipher text '{Cipher_text}'\n")
        f.write("=" * 60 + "\n")
        f.write(f"Total possible combinations: {total_combinations}\n")
        f.write("=" * 60 + "\n\n")
        
        for i, (plain_text, key_text) in enumerate(all_combinations, 1):
            f.write(f"Combination {i:3d}: Plain text = '{plain_text}', Key text = '{key_text}'\n")
    
    print(f"All {total_combinations} combinations have been saved to '{filename}'")
    
    print("\nFirst 10 combinations:")
    for i, (plain_text, key_text) in enumerate(all_combinations[:10], 1):
        print(f"Combination {i:3d}: Plain text = '{plain_text}', Key text = '{key_text}'")
    
    if total_combinations > 10:
        print(f"... and {total_combinations - 10} more combinations saved in the file.")