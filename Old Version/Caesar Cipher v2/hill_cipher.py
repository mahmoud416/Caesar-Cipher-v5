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
    
    # Calculate inverse key matrix
    key_np = np.array(key_matrix)
    det = int(np.round(np.linalg.det(key_np))) % 26
    
    # Find modular inverse of determinant
    det_inv = mod_inverse(det, 26)
    if det_inv is None:
        raise ValueError("Key matrix is not invertible modulo 26")
    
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

def generate_all_invertible_matrices_2x2():
    """Generate all invertible 2x2 matrices modulo 26"""
    matrices = []
    for a in range(26):
        for b in range(26):
            for c in range(26):
                for d in range(26):
                    matrix = [[a, b], [c, d]]
                    if is_matrix_invertible(matrix):
                        matrices.append(matrix)
                        if len(matrices) >= 1000:  # Limit for performance
                            return matrices
    return matrices

def cryptoanalysis(ciphertext, known_plaintext=""):
    """
    Cryptanalysis for Hill Cipher
    Known plaintext attack for 2x2 matrices
    """
    results = []
    
    # For 2x2 matrices only (due to performance)
    if known_plaintext:
        known_plaintext = prepare_text(known_plaintext)
        ciphertext_clean = prepare_text(ciphertext)
        
        if len(known_plaintext) >= 4 and len(ciphertext_clean) >= 4:
            # Try to derive key from known plaintext-ciphertext pair
            try:
                P_block = text_to_matrix(known_plaintext[:4], 2)[:2]
                C_block = text_to_matrix(ciphertext_clean[:4], 2)[:2]
                
                P = np.array(P_block)
                C = np.array(C_block)
                
                # Try to find K such that C = P × K mod 26
                P_inv = None
                for i in range(26):
                    for j in range(26):
                        for k in range(26):
                            for l in range(26):
                                test_inv = [[i, j], [k, l]]
                                if np.array_equal((P @ test_inv) % 26, C):
                                    P_inv = test_inv
                                    break
                            if P_inv:
                                break
                        if P_inv:
                            break
                    if P_inv:
                        break
                
                if P_inv is not None:
                    key = P_inv
                    plaintext = decrypt(ciphertext, key)
                    results.append((key, plaintext))
            except:
                pass
    
    # Brute force for small 2x2 matrices (limited for performance)
    print("Generating invertible matrices (this may take a while)...")
    matrices = generate_all_invertible_matrices_2x2()
    
    for i, key_matrix in enumerate(matrices[:50]):  # Limit to first 50 for performance
        try:
            plaintext = decrypt(ciphertext, key_matrix)
            results.append((key_matrix, plaintext))
        except:
            continue
    
    return results

def mathematical_proof():
    """
    Mathematical Proof for Hill Cipher
    """
    proof = """
    MATHEMATICAL PROOF FOR HILL CIPHER:
    
    Let:
    P = plaintext matrix (n×m)
    K = key matrix (n×n), where det(K) ≠ 0 mod 26
    C = ciphertext matrix = P × K mod 26
    
    Decryption:
    P = C × K⁻¹ mod 26, where K × K⁻¹ ≡ I mod 26
    
    Proof that decryption works:
    C × K⁻¹ = (P × K) × K⁻¹ mod 26
             = P × (K × K⁻¹) mod 26
             = P × I mod 26
             = P mod 26
             = P
    
    Conditions:
    1. Key matrix K must be square (n×n)
    2. Key matrix must be invertible modulo 26
    3. det(K) must be coprime with 26 (gcd(det(K), 26) = 1)
    
    Matrix inversion modulo m:
    K⁻¹ = (det(K))⁻¹ × adj(K) mod 26
    where (det(K))⁻¹ is the modular inverse of det(K) modulo 26
    
    Example for 2×2 matrix:
    K = [[a, b], [c, d]]
    det(K) = (a×d - b×c) mod 26
    adj(K) = [[d, -b], [-c, a]] mod 26
    K⁻¹ = (det(K))⁻¹ × [[d, -b], [-c, a]] mod 26
    """
    return proof