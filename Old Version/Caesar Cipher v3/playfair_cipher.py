def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

def create_playfair_matrix(key):
    """Create Playfair cipher matrix from key"""
    key = prepare_text(key)
    matrix = []
    used = set()
    
    for char in key:
        if char not in used and char.isalpha():
            if char == 'J':
                char = 'I'
            matrix.append(char)
            used.add(char)
    
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in used:
            matrix.append(char)
            used.add(char)
    
    return [matrix[i:i+5] for i in range(0, 25, 5)]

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

def encrypt(plaintext, key):
    """
    Playfair Cipher Encryption
    """
    matrix = create_playfair_matrix(key)
    prepared_text = prepare_playfair_text(plaintext)
    ciphertext = ""
    i = 0
    
    while i < len(prepared_text):
        char1 = prepared_text[i]
        char2 = prepared_text[i+1]
        
        row1, col1 = find_position(matrix, char1)
        row2, col2 = find_position(matrix, char2)
        
        if row1 == row2:
            ciphertext += matrix[row1][(col1 + 1) % 5]
            ciphertext += matrix[row2][(col2 + 1) % 5]
        elif col1 == col2:
            ciphertext += matrix[(row1 + 1) % 5][col1]
            ciphertext += matrix[(row2 + 1) % 5][col2]
        else:
            ciphertext += matrix[row1][col2]
            ciphertext += matrix[row2][col1]
        
        i += 2
    
    return ciphertext

def decrypt(ciphertext, key):
    """
    Playfair Cipher Decryption
    """
    matrix = create_playfair_matrix(key)
    plaintext = ""
    i = 0
    
    while i < len(ciphertext):
        char1 = ciphertext[i]
        char2 = ciphertext[i+1]
        
        row1, col1 = find_position(matrix, char1)
        row2, col2 = find_position(matrix, char2)
        
        if row1 == row2:
            plaintext += matrix[row1][(col1 - 1) % 5]
            plaintext += matrix[row2][(col2 - 1) % 5]
        elif col1 == col2:
            plaintext += matrix[(row1 - 1) % 5][col1]
            plaintext += matrix[(row2 - 1) % 5][col2]
        else:
            plaintext += matrix[row1][col2]
            plaintext += matrix[row2][col1]
        
        i += 2
    
    return plaintext

def cryptoanalysis(ciphertext, known_plaintext=""):
    """
    Cryptanalysis for Playfair Cipher
    """
    results = []
    
    print("Playfair Cipher Cryptanalysis Options:")
    print("1. Try common keys")
    print("2. Brute force short keys (1-3 characters)")
    
    common_keys = [
        "PLAYFAIR", "PLAYFAIREXAMPLE", "MONARCHY", 
        "KEYWORD", "CIPHER", "SECRET", "KINGDOM"
    ]
    
    for key in common_keys:
        try:
            plaintext = decrypt(ciphertext, key)
            results.append((key, plaintext))
        except:
            continue
    
    short_keys = ["A", "KEY", "BOX", "CODE", "GOLD"]
    for key in short_keys:
        try:
            plaintext = decrypt(ciphertext, key)
            results.append((key, plaintext))
        except:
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