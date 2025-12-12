from multiplication_cipher import gcd, mod_inverse

def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

def encrypt(plaintext, a, b):
    """
    Affine Cipher Encryption
    E(x) = (a × x + b) mod 26
    """
    if gcd(a, 26) != 1:
        raise ValueError("Key 'a' must be coprime with 26")
    
    plaintext = prepare_text(plaintext)
    ciphertext = ""
    
    for char in plaintext:
        if char.isalpha():
            x = ord(char) - ord('A')
            encrypted_char = (a * x + b) % 26
            ciphertext += chr(encrypted_char + ord('A'))
        else:
            ciphertext += char
    
    return ciphertext

def decrypt(ciphertext, a, b):
    """
    Affine Cipher Decryption
    D(y) = a⁻¹ × (y - b) mod 26
    """
    a_inv = mod_inverse(a, 26)
    if a_inv is None:
        raise ValueError("Key 'a' has no modular inverse")
    
    plaintext = ""
    
    for char in ciphertext:
        if char.isalpha():
            y = ord(char) - ord('A')
            decrypted_char = (a_inv * (y - b)) % 26
            plaintext += chr(decrypted_char + ord('A'))
        else:
            plaintext += char
    
    return plaintext

def cryptoanalysis(ciphertext):
    """
    Cryptanalysis for Affine Cipher
    """
    valid_a = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]
    results = []
    
    for a in valid_a:
        for b in range(26):
            try:
                plaintext = decrypt(ciphertext, a, b)
                results.append((a, b, plaintext))
            except:
                continue
    return results

def mathematical_proof():
    """
    Mathematical Proof for Affine Cipher
    """
    proof = """
    MATHEMATICAL PROOF FOR AFFINE CIPHER:
    
    Let:
    E(x) = (a × x + b) mod 26, where gcd(a,26)=1
    D(y) = a⁻¹ × (y - b) mod 26, where a × a⁻¹ ≡ 1 mod 26
    
    Proof that D(E(x)) = x:
    D(E(x)) = D((a × x + b) mod 26)
            = a⁻¹ × (((a × x + b) mod 26) - b) mod 26
            = a⁻¹ × (a × x + b - b) mod 26
            = a⁻¹ × (a × x) mod 26
            = (a⁻¹ × a × x) mod 26
            = (1 × x) mod 26
            = x mod 26
            = x
    
    Similarly:
    E(D(y)) = E(a⁻¹ × (y - b) mod 26)
            = (a × (a⁻¹ × (y - b) mod 26) + b) mod 26
            = (a × a⁻¹ × (y - b) + b) mod 26
            = (1 × (y - b) + b) mod 26
            = (y - b + b) mod 26
            = y mod 26
            = y
    
    Where:
    x = plaintext character position (0-25)
    y = ciphertext character position (0-25)
    a, b = keys (a must be coprime with 26)
    a⁻¹ = modular inverse of a
    """
    return proof

if __name__ == "__main__":
    # Test the functions
    test_text = "HELLO"
    test_a = 5  # 5 is coprime with 26
    test_b = 8
    
    encrypted = encrypt(test_text, test_a, test_b)
    decrypted = decrypt(encrypted, test_a, test_b)
    
    print(f"Original: {test_text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Test Passed: {test_text == decrypted}")