def prepare_text(text):
    """Prepare text by converting to uppercase and keeping only alphabetic characters for processing"""
    return ''.join(char.upper() for char in text if char.isalpha())

def create_playfair_matrix(key):
    """Create Playfair cipher matrix from key"""
    if not key or not key.strip():
        key = "PLAYFAIR"
    
    key = prepare_text(key)
    key = key.replace('J', 'I')
    
    matrix = []
    used = set()
    
    for char in key:
        if char not in used:
            matrix.append(char)
            used.add(char)
    
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    for char in alphabet:
        if char not in used:
            matrix.append(char)
            used.add(char)
    
    matrix_5x5 = [matrix[i:i+5] for i in range(0, 25, 5)]
    
    return matrix_5x5

def print_playfair_matrix(matrix):
    """Print the Playfair matrix in a formatted way"""
    print("\nPlayfair Matrix:")
    print("   " + "  ".join(str(i) for i in range(5)))
    print("  " + "-" * 15)
    for i, row in enumerate(matrix):
        print(f"{i} | {'  '.join(row)}")
    print()

def find_position(matrix, char):
    """Find position of character in matrix"""
    char = char.upper()
    if char == 'J':
        char = 'I'
    
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j
    return -1, -1

def prepare_playfair_text(plaintext):
    """Prepare text for Playfair encryption - preserve symbols but only process letters"""
    # Store original text with symbols for later
    original_text = plaintext
    
    # Process only alphabetic characters
    plaintext_clean = prepare_text(plaintext)
    plaintext_clean = plaintext_clean.replace('J', 'I')
    
    prepared = ""
    i = 0
    
    while i < len(plaintext_clean):
        if i == len(plaintext_clean) - 1:
            prepared += plaintext_clean[i] + 'X'
            i += 1
        elif plaintext_clean[i] == plaintext_clean[i+1]:
            prepared += plaintext_clean[i] + 'X'
            i += 1
        else:
            prepared += plaintext_clean[i] + plaintext_clean[i+1]
            i += 2
    
    return prepared

def encrypt_with_symbols(plaintext, key, show_matrix=False, show_steps=False):
    """
    Playfair Cipher Encryption that preserves symbols
    """
    matrix = create_playfair_matrix(key)
    
    if show_matrix:
        print_playfair_matrix(matrix)
    
    # Store symbol positions
    symbols = []
    clean_text_chars = []
    
    for i, char in enumerate(plaintext):
        if char.isalpha():
            clean_text_chars.append(char.upper())
        else:
            symbols.append((i, char))
    
    clean_text = ''.join(clean_text_chars)
    prepared_text = prepare_playfair_text(clean_text)
    
    if show_steps:
        print(f"Original text: {plaintext}")
        print(f"Cleaned text: {clean_text}")
        print(f"Prepared text (after adding X if needed): {prepared_text}")
        print("\nEncryption Steps:")
    
    # Encrypt only the alphabetic part
    ciphertext_clean = ""
    i = 0
    while i < len(prepared_text):
        char1 = prepared_text[i]
        char2 = prepared_text[i+1]
        
        row1, col1 = find_position(matrix, char1)
        row2, col2 = find_position(matrix, char2)
        
        if show_steps:
            print(f"\nPair {i//2 + 1}: {char1}{char2}")
            print(f"Positions: {char1}=({row1},{col1}), {char2}=({row2},{col2})")
        
        if row1 == row2:
            new_char1 = matrix[row1][(col1 + 1) % 5]
            new_char2 = matrix[row2][(col2 + 1) % 5]
            ciphertext_clean += new_char1 + new_char2
            if show_steps:
                print(f"Same Row: {char1}→{new_char1}, {char2}→{new_char2}")
            
        elif col1 == col2:
            new_char1 = matrix[(row1 + 1) % 5][col1]
            new_char2 = matrix[(row2 + 1) % 5][col2]
            ciphertext_clean += new_char1 + new_char2
            if show_steps:
                print(f"Same Column: {char1}→{new_char1}, {char2}→{new_char2}")
            
        else:
            new_char1 = matrix[row1][col2]
            new_char2 = matrix[row2][col1]
            ciphertext_clean += new_char1 + new_char2
            if show_steps:
                print(f"Rectangle: {char1}→{new_char1}, {char2}→{new_char2}")
        
        i += 2
    
    # Reconstruct final ciphertext with symbols
    final_ciphertext = ""
    cipher_index = 0
    symbol_index = 0
    
    for i, char in enumerate(plaintext):
        if char.isalpha():
            if cipher_index < len(ciphertext_clean):
                final_ciphertext += ciphertext_clean[cipher_index]
                cipher_index += 1
        else:
            # Add symbols back in their original positions
            while symbol_index < len(symbols) and symbols[symbol_index][0] == i:
                final_ciphertext += symbols[symbol_index][1]
                symbol_index += 1
    
    if show_steps:
        print(f"\nClean Ciphertext: {ciphertext_clean}")
        print(f"Final Ciphertext with symbols: {final_ciphertext}")
    
    return final_ciphertext

def decrypt_with_symbols(ciphertext, key, show_matrix=False):
    """
    Playfair Cipher Decryption that preserves symbols
    """
    matrix = create_playfair_matrix(key)
    
    if show_matrix:
        print_playfair_matrix(matrix)
    
    # Store symbol positions
    symbols = []
    clean_cipher_chars = []
    
    for i, char in enumerate(ciphertext):
        if char.isalpha():
            clean_cipher_chars.append(char.upper())
        else:
            symbols.append((i, char))
    
    clean_cipher = ''.join(clean_cipher_chars)
    
    # Decrypt only the alphabetic part
    plaintext_clean = ""
    i = 0
    while i < len(clean_cipher):
        char1 = clean_cipher[i]
        char2 = clean_cipher[i+1]
        
        row1, col1 = find_position(matrix, char1)
        row2, col2 = find_position(matrix, char2)
        
        if row1 == row2:
            new_char1 = matrix[row1][(col1 - 1) % 5]
            new_char2 = matrix[row2][(col2 - 1) % 5]
            plaintext_clean += new_char1 + new_char2
            
        elif col1 == col2:
            new_char1 = matrix[(row1 - 1) % 5][col1]
            new_char2 = matrix[(row2 - 1) % 5][col2]
            plaintext_clean += new_char1 + new_char2
            
        else:
            new_char1 = matrix[row1][col2]
            new_char2 = matrix[row2][col1]
            plaintext_clean += new_char1 + new_char2
        
        i += 2
    
    # Reconstruct final plaintext with symbols
    final_plaintext = ""
    plain_index = 0
    symbol_index = 0
    
    for i, char in enumerate(ciphertext):
        if char.isalpha():
            if plain_index < len(plaintext_clean):
                final_plaintext += plaintext_clean[plain_index]
                plain_index += 1
        else:
            # Add symbols back in their original positions
            while symbol_index < len(symbols) and symbols[symbol_index][0] == i:
                final_plaintext += symbols[symbol_index][1]
                symbol_index += 1
    
    return final_plaintext

def encrypt(plaintext, key, show_matrix=False, show_steps=False):
    """Main encryption function - uses the version that preserves symbols"""
    return encrypt_with_symbols(plaintext, key, show_matrix, show_steps)

def decrypt(ciphertext, key, show_matrix=False):
    """Main decryption function - uses the version that preserves symbols"""
    return decrypt_with_symbols(ciphertext, key, show_matrix)

def cryptoanalysis(ciphertext, known_plaintext=""):
    """
    Cryptanalysis for Playfair Cipher - try keys 0 to 25 (A to Z)
    """
    results = []
    
    print("Playfair Cipher Cryptanalysis:")
    print("Trying keys 0 to 25 (A to Z)...")
    
    # Convert numeric keys 0-25 to letters A-Z
    for i in range(26):
        key = chr(i + ord('A'))  # 0->A, 1->B, ..., 25->Z
        try:
            plaintext = decrypt(ciphertext, key, show_matrix=False)
            results.append((i, plaintext))  # Store as (numeric_key, plaintext)
        except Exception as e:
            continue
    
    # If known plaintext is provided, filter results
    if known_plaintext and known_plaintext.strip():
        known_clean = prepare_text(known_plaintext)
        filtered_results = []
        for key_num, plain in results:
            plain_clean = prepare_text(plain)
            if known_clean in plain_clean:
                filtered_results.append((key_num, plain))
        
        if filtered_results:
            print(f"Found {len(filtered_results)} matches with known plaintext!")
            return filtered_results
    
    print(f"Total keys tried: {len(results)}")
    return results

def mathematical_proof():
    """
    Mathematical Proof for Playfair Cipher
    """
    proof = """
    PLAYFAIR CIPHER MATHEMATICAL PROOF
    
    The Playfair cipher operates on digraphs (letter pairs) using a 5×5 matrix.
    
    Encryption Rules:
    1. Same Row:     Replace each letter with the letter to its right
    2. Same Column:  Replace each letter with the letter below it  
    3. Rectangle:    Take the opposite corners of the rectangle
    
    Decryption Rules (Inverse Operations):
    1. Same Row:     Replace each letter with the letter to its left
    2. Same Column:  Replace each letter with the letter above it
    3. Rectangle:    Same as encryption (self-inverse)
    
    Mathematical Representation:
    
    Let M be the 5×5 key matrix.
    For digraph (P1, P2) at positions (r1,c1) and (r2,c2):
    
    Case 1 - Same Row (r1 = r2):
        E(P1) = M[r1, (c1 + 1) mod 5]
        E(P2) = M[r1, (c2 + 1) mod 5]
        D(E(P1)) = M[r1, ((c1 + 1) mod 5 - 1) mod 5] = M[r1, c1] = P1
    
    Case 2 - Same Column (c1 = c2):
        E(P1) = M[(r1 + 1) mod 5, c1] 
        E(P2) = M[(r2 + 1) mod 5, c1]
        D(E(P1)) = M[((r1 + 1) mod 5 - 1) mod 5, c1] = M[r1, c1] = P1
    
    Case 3 - Rectangle (r1 ≠ r2 and c1 ≠ c2):
        E(P1) = M[r1, c2]
        E(P2) = M[r2, c1] 
        D(E(P1)) = M[r1, c2] = E(P1) = C1
        But D(C1, C2) = (M[r1, c2], M[r2, c1]) = (C1, C2)
        
    Important Note: The rectangle case is self-inverse, meaning:
        D(E(P1, P2)) = E(P1, P2) = (C1, C2)
        However, D(C1, C2) = (P1, P2) because the operation is symmetric.
    
    The Playfair cipher works because the decryption rules are exact inverses
    of the encryption rules for all three cases.
    """
    return proof