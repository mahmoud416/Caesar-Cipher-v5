def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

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

def get_valid_keys():
    """Get valid keys (numbers coprime with 26)"""
    return [k for k in range(1, 26) if gcd(k, 26) == 1]

def encrypt(plaintext, key):
    """
    Multiplication Cipher Encryption
    E(x) = (a × x) mod 26 where gcd(a, 26) = 1
    """
    if gcd(key, 26) != 1:
        raise ValueError("Key must be coprime with 26")
    
    plaintext = prepare_text(plaintext)
    ciphertext = ""
    
    for char in plaintext:
        if char.isalpha():
            x = ord(char) - ord('A')
            encrypted_char = (x * key) % 26
            ciphertext += chr(encrypted_char + ord('A'))
        else:
            ciphertext += char
    
    return ciphertext

def decrypt(ciphertext, key):
    """
    Multiplication Cipher Decryption
    D(y) = (a⁻¹ × y) mod 26
    """
    key_inv = mod_inverse(key, 26)
    if key_inv is None:
        raise ValueError("Key has no modular inverse")
    
    plaintext = ""
    
    for char in ciphertext:
        if char.isalpha():
            y = ord(char) - ord('A')
            decrypted_char = (y * key_inv) % 26
            plaintext += chr(decrypted_char + ord('A'))
        else:
            plaintext += char
    
    return plaintext

def cryptoanalysis(ciphertext):
    """
    Cryptanalysis for Multiplication Cipher
    """
    valid_keys = get_valid_keys()
    results = []
    
    for key in valid_keys:
        try:
            plaintext = decrypt(ciphertext, key)
            results.append((key, plaintext))
        except:
            continue
    return results

def mathematical_proof():
    """
    Mathematical Proof for Multiplication Cipher
    """
    proof = """
    MATHEMATICAL PROOF FOR MULTIPLICATION CIPHER:
    
    Let:
    E(x) = (a × x) mod 26, where gcd(a, 26) = 1
    D(y) = (a⁻¹ × y) mod 26, where a × a⁻¹ ≡ 1 mod 26
    
    Proof that D(E(x)) = x:
    D(E(x)) = D((a × x) mod 26)
            = (a⁻¹ × (a × x) mod 26) mod 26
            = (a⁻¹ × a × x) mod 26
            = (1 × x) mod 26
            = x mod 26
            = x
    
    Similarly:
    E(D(y)) = E((a⁻¹ × y) mod 26)
            = (a × (a⁻¹ × y) mod 26) mod 26
            = (a × a⁻¹ × y) mod 26
            = (1 × y) mod 26
            = y mod 26
            = y
    
    Where:
    x = plaintext character position (0-25)
    y = ciphertext character position (0-25)
    a = key (must be coprime with 26)
    a⁻¹ = modular inverse of a
    """
    return proof

if __name__ == "__main__":
    # Test the functions
    test_text = "HELLO"
    test_key = 3  # 3 is coprime with 26
    
    encrypted = encrypt(test_text, test_key)
    decrypted = decrypt(encrypted, test_key)
    
    print(f"Original: {test_text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Test Passed: {test_text == decrypted}")