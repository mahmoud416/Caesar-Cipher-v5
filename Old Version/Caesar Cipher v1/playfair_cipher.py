def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

def create_playfair_matrix(key):
    """Create Playfair cipher matrix from key"""
    key = prepare_text(key)
    matrix = []
    used = set()
    
    # Add key characters
    for char in key:
        if char not in used and char.isalpha():
            # Replace J with I
            if char == 'J':
                char = 'I'
            matrix.append(char)
            used.add(char)
    
    # Add remaining alphabet (combining I and J)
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
        
        if row1 == row2:  # Same row
            ciphertext += matrix[row1][(col1 + 1) % 5]
            ciphertext += matrix[row2][(col2 + 1) % 5]
        elif col1 == col2:  # Same column
            ciphertext += matrix[(row1 + 1) % 5][col1]
            ciphertext += matrix[(row2 + 1) % 5][col2]
        else:  # Rectangle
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
        
        if row1 == row2:  # Same row
            plaintext += matrix[row1][(col1 - 1) % 5]
            plaintext += matrix[row2][(col2 - 1) % 5]
        elif col1 == col2:  # Same column
            plaintext += matrix[(row1 - 1) % 5][col1]
            plaintext += matrix[(row2 - 1) % 5][col2]
        else:  # Rectangle
            plaintext += matrix[row1][col2]
            plaintext += matrix[row2][col1]
        
        i += 2
    
    return plaintext

if __name__ == "__main__":
    # Test the functions
    test_text = "HELLO"
    test_key = "PLAYFAIREXAMPLE"
    
    encrypted = encrypt(test_text, test_key)
    decrypted = decrypt(encrypted, test_key)
    
    print(f"Original: {test_text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")