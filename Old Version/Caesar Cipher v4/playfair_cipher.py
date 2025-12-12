def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

def create_playfair_matrix(key):
    """Create Playfair cipher matrix from key"""
    # إذا كان المفتاح فارغاً، استخدم المصفوفة الافتراضية
    if not key.strip():
        key = "PLAYFAIR"
    
    key = prepare_text(key)
    # Replace J with I in the key
    key = key.replace('J', 'I')
    
    matrix = []
    used = set()
    
    # Add unique characters from key first
    for char in key:
        if char not in used:
            matrix.append(char)
            used.add(char)
    
    # Add remaining alphabet characters (A-Z excluding J)
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    for char in alphabet:
        if char not in used:
            matrix.append(char)
            used.add(char)
    
    # Convert to 5x5 matrix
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
    """Prepare text for Playfair encryption"""
    plaintext = prepare_text(plaintext)
    # Replace J with I in plaintext
    plaintext = plaintext.replace('J', 'I')
    
    prepared = ""
    i = 0
    
    while i < len(plaintext):
        if i == len(plaintext) - 1:
            prepared += plaintext[i] + 'X'
            i += 1
        elif plaintext[i] == plaintext[i+1]:
            prepared += plaintext[i] + 'X'
            i += 1
        else:
            prepared += plaintext[i] + plaintext[i+1]
            i += 2
    
    return prepared

def encrypt(plaintext, key, show_matrix=False, show_steps=False):
    """
    Playfair Cipher Encryption
    """
    matrix = create_playfair_matrix(key)
    
    if show_matrix:
        print_playfair_matrix(matrix)
    
    prepared_text = prepare_playfair_text(plaintext)
    ciphertext = ""
    
    if show_steps:
        print(f"Original text: {plaintext}")
        print(f"Prepared text (after adding X if needed): {prepared_text}")
        print("\nEncryption Steps:")
    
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
            ciphertext += new_char1 + new_char2
            if show_steps:
                print(f"Same Row: {char1}→{new_char1}, {char2}→{new_char2}")
            
        elif col1 == col2:
            new_char1 = matrix[(row1 + 1) % 5][col1]
            new_char2 = matrix[(row2 + 1) % 5][col2]
            ciphertext += new_char1 + new_char2
            if show_steps:
                print(f"Same Column: {char1}→{new_char1}, {char2}→{new_char2}")
            
        else:
            new_char1 = matrix[row1][col2]
            new_char2 = matrix[row2][col1]
            ciphertext += new_char1 + new_char2
            if show_steps:
                print(f"Rectangle: {char1}→{new_char1}, {char2}→{new_char2}")
        
        i += 2
    
    if show_steps:
        print(f"\nFinal Ciphertext: {ciphertext}")
    return ciphertext

def decrypt(ciphertext, key, show_matrix=False):
    """
    Playfair Cipher Decryption
    """
    matrix = create_playfair_matrix(key)
    
    if show_matrix:
        print_playfair_matrix(matrix)
    
    plaintext = ""
    
    i = 0
    while i < len(ciphertext):
        char1 = ciphertext[i]
        char2 = ciphertext[i+1]
        
        row1, col1 = find_position(matrix, char1)
        row2, col2 = find_position(matrix, char2)
        
        if row1 == row2:
            new_char1 = matrix[row1][(col1 - 1) % 5]
            new_char2 = matrix[row2][(col2 - 1) % 5]
            plaintext += new_char1 + new_char2
            
        elif col1 == col2:
            new_char1 = matrix[(row1 - 1) % 5][col1]
            new_char2 = matrix[(row2 - 1) % 5][col2]
            plaintext += new_char1 + new_char2
            
        else:
            new_char1 = matrix[row1][col2]
            new_char2 = matrix[row2][col1]
            plaintext += new_char1 + new_char2
        
        i += 2
    
    return plaintext

def cryptoanalysis(ciphertext, known_plaintext=""):
    """
    Cryptanalysis for Playfair Cipher
    """
    results = []
    
    print("Playfair Cipher Cryptanalysis:")
    print("Trying common keys...")
    
    common_keys = [
        "PLAYFAIR", "PLAYFAIREXAMPLE", "MONARCHY", 
        "KEYWORD", "CIPHER", "SECRET", "KINGDOM",
        "JACK", "QUEEN", "LONDON", "PARIS"
    ]
    
    for key in common_keys:
        try:
            plaintext = decrypt(ciphertext, key, show_matrix=False)
            results.append((key, plaintext))
        except Exception as e:
            continue
    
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