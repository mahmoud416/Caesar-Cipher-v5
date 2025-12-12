def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

def encrypt(plaintext, key):
    """
    Autokey Cipher Encryption
    """
    plaintext = prepare_text(plaintext)
    
    # Handle numeric keys by converting to letters
    if isinstance(key, int) or (isinstance(key, str) and key.isdigit()):
        key_num = int(key)
        if key_num < 0 or key_num > 25:
            key_num = key_num % 26
        key = chr(key_num + ord('A'))
    else:
        key = prepare_text(key)
    
    if not plaintext:
        return ""
    
    if not key:
        key = "A"  # Default key if empty
    
    plain_nums = [ord(char) - ord('A') for char in plaintext]
    key_nums = [ord(char) - ord('A') for char in key]
    
    # Generate key stream: initial key + plaintext (excluding last part)
    key_stream = key_nums + plain_nums[:-len(key_nums)]
    
    cipher_nums = []
    for i in range(len(plain_nums)):
        cipher_num = (plain_nums[i] + key_stream[i]) % 26
        cipher_nums.append(cipher_num)
    
    ciphertext = ''.join(chr(num + ord('A')) for num in cipher_nums)
    
    return ciphertext

def decrypt(ciphertext, key):
    """
    Autokey Cipher Decryption
    """
    ciphertext = prepare_text(ciphertext)
    
    # Handle numeric keys by converting to letters
    if isinstance(key, int) or (isinstance(key, str) and key.isdigit()):
        key_num = int(key)
        if key_num < 0 or key_num > 25:
            key_num = key_num % 26
        key = chr(key_num + ord('A'))
    else:
        key = prepare_text(key)
    
    if not ciphertext:
        return ""
    
    if not key:
        key = "A"  # Default key if empty
    
    cipher_nums = [ord(char) - ord('A') for char in ciphertext]
    key_nums = [ord(char) - ord('A') for char in key]
    
    plain_nums = []
    key_stream = key_nums.copy()
    
    for i in range(len(cipher_nums)):
        if i < len(key_stream):
            plain_num = (cipher_nums[i] - key_stream[i]) % 26
        else:
            plain_num = (cipher_nums[i] - plain_nums[i - len(key_nums)]) % 26
        
        plain_nums.append(plain_num)
        
        # Add to key stream for next iterations
        if i >= len(key_stream):
            key_stream.append(plain_nums[i - len(key_nums)])
    
    plaintext = ''.join(chr(num + ord('A')) for num in plain_nums)
    
    return plaintext

def cryptoanalysis(ciphertext, known_plaintext_start=""):
    """
    Cryptanalysis for Autokey Cipher
    """
    results = []
    
    if known_plaintext_start:
        known_plaintext_start = prepare_text(known_plaintext_start)
        ciphertext_clean = prepare_text(ciphertext)
        
        if len(known_plaintext_start) <= len(ciphertext_clean):
            derived_key_nums = []
            for i in range(min(len(known_plaintext_start), len(ciphertext_clean))):
                c_val = ord(ciphertext_clean[i]) - ord('A')
                p_val = ord(known_plaintext_start[i]) - ord('A')
                k_val = (c_val - p_val) % 26
                derived_key_nums.append(k_val)
            
            derived_key = ''.join(chr(num + ord('A')) for num in derived_key_nums)
            plaintext = decrypt(ciphertext, derived_key)
            results.append((derived_key, plaintext))
    
    # Try common short keys
    common_keys = ["A", "KEY", "KING", "QUEEN", "CIPHER", "SECRET", "CODE"]
    
    for key_test in common_keys:
        try:
            plaintext = decrypt(ciphertext, key_test)
            results.append((key_test, plaintext))
        except:
            continue
    
    # Try single letter keys
    for i in range(26):
        key_test = chr(i + ord('A'))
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