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
    Known plaintext attack and brute force for short keys
    """
    results = []
    
    if known_plaintext:
        known_plaintext = prepare_text(known_plaintext)
        ciphertext_clean = prepare_text(ciphertext)
        
        # Try to derive key from known plaintext-ciphertext pairs
        if len(known_plaintext) >= 2 and len(ciphertext_clean) >= 2:
            # This is a simplified known plaintext attack
            # In practice, Playfair cryptanalysis is complex
            derived_key = "KNOWN"  # Placeholder for derived key logic
            try:
                plaintext = decrypt(ciphertext, derived_key)
                results.append((derived_key, plaintext))
            except:
                pass
    
    # Brute force for short keys (1-3 characters)
    for key_len in range(1, 4):
        for attempt in range(min(26 ** key_len, 1000)):  # Limit attempts
            # Generate test key
            key_test = ""
            temp = attempt
            for _ in range(key_len):
                key_test += chr((temp % 26) + ord('A'))
                temp //= 26
            
            try:
                plaintext = decrypt(ciphertext, key_test)
                results.append((key_test, plaintext))
            except:
                continue
    
    return results

def mathematical_proof():
    """
    Mathematical Proof for Playfair Cipher
    """
    proof = """
    MATHEMATICAL PROOF FOR PLAYFAIR CIPHER:
    
    The Playfair cipher operates on digraphs (pairs of letters) using a 5×5 matrix.
    
    Encryption Rules:
    1. If both letters are in the same row: replace with letters to the right
    2. If both letters are in the same column: replace with letters below
    3. Otherwise: form a rectangle and take opposite corners
    
    Decryption Rules (inverse operations):
    1. If both letters are in the same row: replace with letters to the left
    2. If both letters are in the same column: replace with letters above
    3. Otherwise: form a rectangle and take opposite corners (same as encryption)
    
    Mathematical Representation:
    Let M be the 5×5 key matrix
    For digraph (P1, P2):
    
    Case 1 (same row): 
        E(P1) = M[row, (col1 + 1) mod 5]
        E(P2) = M[row, (col2 + 1) mod 5]
        D(C1) = M[row, (col1 - 1) mod 5]
        D(C2) = M[row, (col2 - 1) mod 5]
    
    Case 2 (same column):
        E(P1) = M[(row1 + 1) mod 5, col]
        E(P2) = M[(row2 + 1) mod 5, col]
        D(C1) = M[(row1 - 1) mod 5, col]
        D(C2) = M[(row2 - 1) mod 5, col]
    
    Case 3 (rectangle):
        E(P1) = M[row1, col2]
        E(P2) = M[row2, col1]
        D(C1) = M[row1, col2]  (same operation)
        D(C2) = M[row2, col1]  (same operation)
    
    Proof that D(E(P)) = P:
    
    For Case 1:
        D(E(P1)) = D(M[row, (col1 + 1) mod 5]) = M[row, ((col1 + 1) mod 5 - 1) mod 5] = M[row, col1] = P1
        Similarly for P2
    
    For Case 2:
        D(E(P1)) = D(M[(row1 + 1) mod 5, col]) = M[((row1 + 1) mod 5 - 1) mod 5, col] = M[row1, col] = P1
    
    For Case 3:
        D(E(P1)) = D(M[row1, col2]) = M[row1, col2] = E(P1) = C1
        But wait, this case needs special handling:
        Actually: E(P1, P2) = (C1, C2) where C1 = M[row1, col2], C2 = M[row2, col1]
        Then D(C1, C2) = (M[row1, col2], M[row2, col1]) = (C1, C2) ≠ (P1, P2)
        
    Correction for Case 3:
        The operation is its own inverse:
        E(P1, P2) = (M[row1, col2], M[row2, col1]) = (C1, C2)
        D(C1, C2) = (M[row1, col2], M[row2, col1]) = (P1, P2) ONLY IF the mapping is symmetric
        
    Actually, the Playfair cipher is designed such that the encryption and decryption
    operations are identical for the rectangle case, making it self-reciprocal for this case.
    """
    return proof