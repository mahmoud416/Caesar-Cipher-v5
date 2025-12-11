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
    return [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]

def get_valid_keys_in_range(start, end):
    """Get valid keys within a specific range"""
    valid_keys = get_valid_keys()
    return [k for k in valid_keys if start <= k <= end]

def encrypt(plaintext, key):
    """
    Multiplication Cipher Encryption
    E(x) = (a × x) mod 26 where gcd(a, 26) = 1
    """
    # Check if key is a single number or interval
    if isinstance(key, tuple) and len(key) == 2:
        # Interval multiplication cipher
        start_key, end_key = key
        return encrypt_interval(plaintext, start_key, end_key)
    else:
        # Standard multiplication cipher
        return encrypt_single(plaintext, key)

def encrypt_single(plaintext, key):
    """Standard multiplication cipher with single key"""
    valid_keys = get_valid_keys()
    if key not in valid_keys:
        raise ValueError(f"Key must be coprime with 26. Valid keys: {valid_keys}")
    
    plaintext = prepare_text(plaintext)
    if not plaintext:
        return ""
    
    ciphertext = ""
    
    for char in plaintext:
        if char.isalpha():
            x = ord(char) - ord('A')
            encrypted_char = (x * key) % 26
            ciphertext += chr(encrypted_char + ord('A'))
    
    return ciphertext

def encrypt_interval(plaintext, start_key, end_key):
    """
    Interval Multiplication Cipher Encryption
    Uses different keys from start_key to end_key sequentially
    """
    valid_keys = get_valid_keys_in_range(start_key, end_key)
    if not valid_keys:
        raise ValueError(f"No valid keys in range [{start_key}, {end_key}]. Valid keys: {get_valid_keys()}")
    
    plaintext = prepare_text(plaintext)
    if not plaintext:
        return ""
    
    ciphertext = ""
    key_index = 0
    
    for char in plaintext:
        if char.isalpha():
            key = valid_keys[key_index % len(valid_keys)]
            x = ord(char) - ord('A')
            encrypted_char = (x * key) % 26
            ciphertext += chr(encrypted_char + ord('A'))
            key_index += 1
    
    return ciphertext

def decrypt(ciphertext, key):
    """
    Multiplication Cipher Decryption
    D(y) = (a⁻¹ × y) mod 26
    """
    # Check if key is a single number or interval
    if isinstance(key, tuple) and len(key) == 2:
        # Interval multiplication cipher
        start_key, end_key = key
        return decrypt_interval(ciphertext, start_key, end_key)
    else:
        # Standard multiplication cipher
        return decrypt_single(ciphertext, key)

def decrypt_single(ciphertext, key):
    """Standard multiplication cipher decryption with single key"""
    valid_keys = get_valid_keys()
    if key not in valid_keys:
        raise ValueError(f"Key must be coprime with 26. Valid keys: {valid_keys}")
    
    key_inv = mod_inverse(key, 26)
    if key_inv is None:
        raise ValueError("Key has no modular inverse")
    
    plaintext = ""
    
    for char in ciphertext:
        if char.isalpha():
            y = ord(char) - ord('A')
            decrypted_char = (y * key_inv) % 26
            plaintext += chr(decrypted_char + ord('A'))
    
    return plaintext

def decrypt_interval(ciphertext, start_key, end_key):
    """
    Interval Multiplication Cipher Decryption
    Uses different keys from start_key to end_key sequentially
    """
    valid_keys = get_valid_keys_in_range(start_key, end_key)
    if not valid_keys:
        raise ValueError(f"No valid keys in range [{start_key}, {end_key}]. Valid keys: {get_valid_keys()}")
    
    plaintext = ""
    key_index = 0
    
    for char in ciphertext:
        if char.isalpha():
            key = valid_keys[key_index % len(valid_keys)]
            key_inv = mod_inverse(key, 26)
            if key_inv is None:
                raise ValueError(f"Key {key} has no modular inverse")
            
            y = ord(char) - ord('A')
            decrypted_char = (y * key_inv) % 26
            plaintext += chr(decrypted_char + ord('A'))
            key_index += 1
    
    return plaintext

def cryptoanalysis(ciphertext):
    """
    Cryptanalysis for Multiplication Cipher - try ALL keys 0-25
    """
    results = []
    
    for key in range(0, 26):  # Try all keys from 0 to 25
        try:
            # For valid keys, decrypt normally
            if key in get_valid_keys():
                plaintext = decrypt_single(ciphertext, key)
                results.append((key, plaintext, "Valid"))
            else:
                # For invalid keys, try to decrypt anyway and show error
                try:
                    key_inv = mod_inverse(key, 26)
                    if key_inv is None:
                        plaintext = "INVALID KEY - No modular inverse"
                    else:
                        plaintext = decrypt_single(ciphertext, key)
                    results.append((key, plaintext, "Invalid"))
                except:
                    results.append((key, "INVALID KEY - Cannot decrypt", "Invalid"))
        except Exception as e:
            results.append((key, f"ERROR: {str(e)}", "Error"))
    
    return results

def cryptoanalysis_interval(ciphertext, start_key, end_key):
    """
    Cryptanalysis for Interval Multiplication Cipher
    """
    valid_keys = get_valid_keys_in_range(start_key, end_key)
    results = []
    
    for key in valid_keys:
        try:
            plaintext = decrypt_single(ciphertext, key)
            results.append((key, plaintext, "Valid"))  # Now returns 3 values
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
    
    Valid keys (coprime with 26): 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25
    
    INTERVAL MULTIPLICATION CIPHER:
    Uses multiple keys sequentially from a specified range.
    Example: With interval [3, 7], it will use keys 3, 5, 7 repeatedly.
    """
    return proof