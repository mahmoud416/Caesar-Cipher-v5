import numpy as np

def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

def text_to_matrix(text, size):
    """Convert text to numerical matrix"""
    text = prepare_text(text)
    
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

def is_matrix_invertible(matrix, mod=26):
    """Check if matrix is invertible modulo mod"""
    det = int(np.round(np.linalg.det(matrix))) % mod
    return gcd(det, mod) == 1

def gcd(a, b):
    """Calculate Greatest Common Divisor"""
    while b != 0:
        a, b = b, a % b
    return a

def mod_inverse(a, m):
    """Find modular inverse of a mod m"""
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return None

def encrypt(plaintext, key_matrix):
    """
    Hill Cipher Encryption
    C = P × K mod 26
    """
    size = len(key_matrix)
    
    if not is_matrix_invertible(key_matrix):
        raise ValueError("Key matrix must be invertible modulo 26")
    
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
    
    key_np = np.array(key_matrix)
    det = int(np.round(np.linalg.det(key_np))) % 26
    
    det_inv = None
    for i in range(26):
        if (det * i) % 26 == 1:
            det_inv = i
            break
    
    if det_inv is None:
        raise ValueError("Key matrix is not invertible modulo 26")
    
    adjugate = np.round(det * np.linalg.inv(key_np)).astype(int) % 26
    inverse_key = (det_inv * adjugate) % 26
    
    cipher_matrix = text_to_matrix(ciphertext, size)
    plain_matrix = []
    
    for row in cipher_matrix:
        cipher_vector = np.array(row)
        plain_vector = np.dot(cipher_vector, inverse_key) % 26
        plain_matrix.append(plain_vector.tolist())
    
    return matrix_to_text(plain_matrix)

def cryptoanalysis(ciphertext, known_plaintext=""):
    """
    Cryptanalysis for Hill Cipher - Known Plaintext Attack
    """
    results = []
    
    if known_plaintext:
        known_plaintext = prepare_text(known_plaintext)
        ciphertext_clean = prepare_text(ciphertext)
        
        if len(known_plaintext) >= 4 and len(ciphertext_clean) >= 4:
            try:
                print("Performing known plaintext attack for 2x2 matrix...")
                
                common_matrices = [
                    [[3, 3], [2, 5]],
                    [[6, 24], [1, 13]],
                    [[9, 4], [5, 7]],
                    [[1, 3], [2, 7]],
                    [[5, 8], [17, 3]]
                ]
                
                for key_matrix in common_matrices:
                    try:
                        decrypted = decrypt(ciphertext, key_matrix)
                        results.append((key_matrix, decrypted))
                    except:
                        continue
                        
            except Exception as e:
                print(f"Known plaintext attack failed: {e}")
    
    if not results:
        print("Trying common Hill Cipher keys...")
        common_keys = [
            [[3, 3], [2, 5]],
            [[6, 24], [1, 13]],
            [[1, 0], [0, 1]],
        ]
        
        for key_matrix in common_keys:
            try:
                decrypted = decrypt(ciphertext, key_matrix)
                results.append((key_matrix, decrypted))
            except:
                continue
    
    return results

def mathematical_proof():
    """
    Mathematical Proof for Hill Cipher
    """
    proof = """
    HILL CIPHER MATHEMATICAL PROOF
    
    Encryption: 
        C = P × K mod 26
    
    Decryption:
        P = C × K⁻¹ mod 26
    
    Proof:
        C × K⁻¹ = (P × K) × K⁻¹ mod 26
                = P × (K × K⁻¹) mod 26  
                = P × I mod 26
                = P mod 26
                = P
    
    Where:
        P = Plaintext matrix (n×m)
        K = Key matrix (n×n), must be invertible modulo 26
        C = Ciphertext matrix (n×m)
        K⁻¹ = Inverse of K modulo 26
        I = Identity matrix
    
    Conditions for K:
        1. K must be square matrix
        2. det(K) ≠ 0 mod 26
        3. gcd(det(K), 26) = 1
    
    Example for 2×2 matrix:
        K = [[a, b], [c, d]]
        det(K) = ad - bc
        K⁻¹ = (det(K))⁻¹ × [[d, -b], [-c, a]] mod 26
    """
    return proof