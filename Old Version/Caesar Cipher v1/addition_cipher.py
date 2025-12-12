def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

def encrypt(plaintext, key):
    """
    Addition Cipher Encryption
    E(x) = (x + k) mod 26
    """
    plaintext = prepare_text(plaintext)
    ciphertext = ""
    
    for char in plaintext:
        if char.isalpha():
            x = ord(char) - ord('A')
            encrypted_char = (x + key) % 26
            ciphertext += chr(encrypted_char + ord('A'))
        else:
            ciphertext += char
    
    return ciphertext

def decrypt(ciphertext, key):
    """
    Addition Cipher Decryption
    D(y) = (y - k) mod 26
    """
    plaintext = ""
    
    for char in ciphertext:
        if char.isalpha():
            y = ord(char) - ord('A')
            decrypted_char = (y - key) % 26
            plaintext += chr(decrypted_char + ord('A'))
        else:
            plaintext += char
    
    return plaintext

def cryptoanalysis(ciphertext):
    """
    Cryptanalysis for Addition Cipher - Brute Force
    """
    results = []
    for k in range(26):
        plaintext = decrypt(ciphertext, k)
        results.append((k, plaintext))
    return results

def mathematical_proof():
    """
    Mathematical Proof for Addition Cipher
    """
    proof = """
    MATHEMATICAL PROOF FOR ADDITION CIPHER:
    
    Let:
    E(x) = (x + k) mod 26
    D(y) = (y - k) mod 26
    
    Proof that D(E(x)) = x:
    D(E(x)) = D((x + k) mod 26)
            = ((x + k) mod 26 - k) mod 26
            = (x + k - k) mod 26
            = x mod 26
            = x
    
    Similarly:
    E(D(y)) = E((y - k) mod 26)
            = ((y - k) mod 26 + k) mod 26
            = (y - k + k) mod 26
            = y mod 26
            = y
    
    Where:
    x = plaintext character position (0-25)
    y = ciphertext character position (0-25)
    k = key
    """
    return proof

if __name__ == "__main__":
    # Test the functions
    test_text = "HELLO"
    test_key = 3
    
    encrypted = encrypt(test_text, test_key)
    decrypted = decrypt(encrypted, test_key)
    
    print(f"Original: {test_text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Test Passed: {test_text == decrypted}")