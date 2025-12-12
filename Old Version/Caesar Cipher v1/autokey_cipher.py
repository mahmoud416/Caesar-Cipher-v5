def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

def encrypt(plaintext, key):
    """
    Autokey Cipher Encryption
    """
    plaintext = prepare_text(plaintext)
    key = prepare_text(key)
    
    if not plaintext or not key:
        return ""
    
    # Convert to numerical values
    plain_nums = [ord(char) - ord('A') for char in plaintext]
    key_nums = [ord(char) - ord('A') for char in key]
    
    # Generate key stream (key + plaintext)
    key_stream = key_nums + plain_nums[:-len(key_nums)]
    
    # Encrypt
    cipher_nums = []
    for i in range(len(plain_nums)):
        cipher_num = (plain_nums[i] + key_stream[i]) % 26
        cipher_nums.append(cipher_num)
    
    # Convert back to text
    ciphertext = ''.join(chr(num + ord('A')) for num in cipher_nums)
    return ciphertext

def decrypt(ciphertext, key):
    """
    Autokey Cipher Decryption
    """
    ciphertext = prepare_text(ciphertext)
    key = prepare_text(key)
    
    if not ciphertext or not key:
        return ""
    
    # Convert to numerical values
    cipher_nums = [ord(char) - ord('A') for char in ciphertext]
    key_nums = [ord(char) - ord('A') for char in key]
    
    # Decrypt
    plain_nums = []
    key_stream = key_nums.copy()
    
    for i in range(len(cipher_nums)):
        if i < len(key_stream):
            # Use key stream
            plain_num = (cipher_nums[i] - key_stream[i]) % 26
        else:
            # Use previous plaintext as key
            plain_num = (cipher_nums[i] - plain_nums[i - len(key_nums)]) % 26
        
        plain_nums.append(plain_num)
        
        # Add to key stream for next iterations
        if i >= len(key_stream):
            key_stream.append(plain_nums[i - len(key_nums)])
    
    # Convert back to text
    plaintext = ''.join(chr(num + ord('A')) for num in plain_nums)
    return plaintext

def cryptoanalysis(ciphertext, known_plaintext_start=""):
    """
    Cryptanalysis for Autokey Cipher
    """
    results = []
    
    if known_plaintext_start:
        # Known plaintext attack
        known_plaintext_start = prepare_text(known_plaintext_start)
        ciphertext_clean = prepare_text(ciphertext)
        
        if len(known_plaintext_start) <= len(ciphertext_clean):
            # Derive key from known plaintext
            derived_key_nums = []
            for i in range(min(len(known_plaintext_start), len(ciphertext_clean))):
                c_val = ord(ciphertext_clean[i]) - ord('A')
                p_val = ord(known_plaintext_start[i]) - ord('A')
                k_val = (c_val - p_val) % 26
                derived_key_nums.append(k_val)
            
            derived_key = ''.join(chr(num + ord('A')) for num in derived_key_nums)
            plaintext = decrypt(ciphertext, derived_key)
            results.append((derived_key, plaintext))
    
    # Brute force for short keys
    for key_len in range(1, 4):  # Try keys up to 3 characters
        for attempt in range(min(26 ** key_len, 1000)):  # Limit attempts
            # Generate test key
            key_test_nums = []
            temp = attempt
            for _ in range(key_len):
                key_test_nums.append(temp % 26)
                temp //= 26
            
            key_test = ''.join(chr(num + ord('A')) for num in key_test_nums)
            
            try:
                plaintext = decrypt(ciphertext, key_test)
                results.append((key_test, plaintext))
            except:
                continue
    
    return results

def mathematical_proof():
    """
    Mathematical Proof for Autokey Cipher
    """
    proof = """
    MATHEMATICAL PROOF FOR AUTOKEY CIPHER:
    
    Let:
    P = P₁P₂...Pₙ (plaintext)
    K = K₁P₁P₂...Pₙ₋₁ (key stream)
    E(Pᵢ) = (Pᵢ + Kᵢ) mod 26
    
    Decryption:
    D(Cᵢ) = (Cᵢ - Kᵢ) mod 26
    Kᵢ₊₁ = Pᵢ
    
    Proof:
    D(E(Pᵢ)) = ((Pᵢ + Kᵢ) - Kᵢ) mod 26 = Pᵢ
    
    The key stream is self-generating:
    K₁ (initial key)
    K₂ = P₁ = D(C₁) - K₁
    K₃ = P₂ = D(C₂) - K₂
    ...
    Kᵢ₊₁ = Pᵢ = D(Cᵢ) - Kᵢ
    
    This creates a recursive relationship where each plaintext character
    becomes part of the key for the next character.
    """
    return proof

if __name__ == "__main__":
    # Test the functions
    test_text = "HELLO"
    test_key = "KEY"
    
    encrypted = encrypt(test_text, test_key)
    decrypted = decrypt(encrypted, test_key)
    
    print(f"Original: {test_text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    print(f"Test Passed: {test_text == decrypted}")