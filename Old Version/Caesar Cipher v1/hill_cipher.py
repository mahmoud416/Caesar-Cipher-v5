import numpy as np

def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

def text_to_matrix(text, size):
    """Convert text to numerical matrix"""
    text = prepare_text(text)
    
    # Pad with 'X' if necessary
    while len(text) % size != 0:
        text += 'X'
    
    matrix = []
    for i in range(0, len(text), size):
        block = text[i:i+size]
        row = [ord(char) - ord('A') for char in block]
        matrix.append(row)
    
    return matrix

def matrix_to_text(matrix):
    """Convert numerical matrix to text"""
    text = ""
    for row in matrix:
        for num in row:
            text += chr(int(num) + ord('A'))
    return text

def encrypt(plaintext, key_matrix):
    """
    Hill Cipher Encryption
    C = P × K mod 26
    """
    size = len(key_matrix)
    plain_matrix = text_to_matrix(plaintext, size)
    cipher_matrix = []
    
    key_np = np.array(key_matrix)
    
    for row in plain_matrix:
        plain_vector = np.array(row)
        cipher_vector = np.dot(plain_vector, key_np) % 26
        cipher_matrix.append(cipher_vector.tolist())
    
    return matrix_to_text(cipher_matrix)

def decrypt(ciphertext, key_matrix):
    """
    Hill Cipher Decryption
    P = C × K⁻¹ mod 26
    """
    size = len(key_matrix)
    
    # Calculate inverse key matrix
    key_np = np.array(key_matrix)
    det = int(np.round(np.linalg.det(key_np))) % 26
    
    # Find modular inverse of determinant
    det_inv = None
    for i in range(26):
        if (det * i) % 26 == 1:
            det_inv = i
            break
    
    if det_inv is None:
        raise ValueError("Key matrix is not invertible")
    
    # Calculate adjugate matrix
    adjugate = np.round(det * np.linalg.inv(key_np)).astype(int) % 26
    inverse_key = (det_inv * adjugate) % 26
    
    cipher_matrix = text_to_matrix(ciphertext, size)
    plain_matrix = []
    
    for row in cipher_matrix:
        cipher_vector = np.array(row)
        plain_vector = np.dot(cipher_vector, inverse_key) % 26
        plain_matrix.append(plain_vector.tolist())
    
    return matrix_to_text(plain_matrix)

if __name__ == "__main__":
    # Test the functions
    test_text = "HELLO"
    test_key = [[2, 1], [3, 4]]  # 2x2 key matrix
    
    encrypted = encrypt(test_text, test_key)
    decrypted = decrypt(encrypted, test_key)
    
    print(f"Original: {test_text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")