def prepare_text(text):
    """Prepare text by converting to uppercase and removing non-alphabetic characters"""
    return ''.join(char.upper() for char in text if char.isalpha())

def encrypt(plaintext, key):
    """
    Vigenère Cipher Encryption
    """
    plaintext = prepare_text(plaintext)
    key = prepare_text(key)
    
    if not plaintext or not key:
        return ""
    
    ciphertext = ""
    key_index = 0
    
    for char in plaintext:
        if char.isalpha():
            p_val = ord(char) - ord('A')
            k_val = ord(key[key_index % len(key)]) - ord('A')
            c_val = (p_val + k_val) % 26
            ciphertext += chr(c_val + ord('A'))
            key_index += 1
        else:
            ciphertext += char
    
    return ciphertext

def decrypt(ciphertext, key):
    """
    Vigenère Cipher Decryption
    """
    key = prepare_text(key)
    ciphertext = prepare_text(ciphertext)
    
    plaintext = ""
    key_index = 0
    
    for char in ciphertext:
        if char.isalpha():
            c_val = ord(char) - ord('A')
            k_val = ord(key[key_index % len(key)]) - ord('A')
            p_val = (c_val - k_val) % 26
            plaintext += chr(p_val + ord('A'))
            key_index += 1
        else:
            plaintext += char
    
    return plaintext

def find_repeated_sequences(ciphertext, seq_len=3):
    """
    Find repeated sequences for Kasiski examination
    """
    sequences = {}
    clean_text = prepare_text(ciphertext)
    
    for i in range(len(clean_text) - seq_len + 1):
        seq = clean_text[i:i+seq_len]
        if seq in sequences:
            sequences[seq].append(i)
        else:
            sequences[seq] = [i]
    
    return {seq: positions for seq, positions in sequences.items() if len(positions) > 1}

def find_key_length(ciphertext):
    """
    Find probable key length using Kasiski examination
    """
    sequences = find_repeated_sequences(ciphertext)
    distances = []
    
    for seq, positions in sequences.items():
        for i in range(len(positions)-1):
            distances.append(positions[i+1] - positions[i])
    
    if distances:
        import math
        from functools import reduce
        key_length = reduce(math.gcd, distances)
        return key_length if key_length > 0 else 1
    return 1

def frequency_analysis(text):
    """
    Perform frequency analysis on text
    """
    freq = [0] * 26
    total = 0
    
    for char in text:
        if char.isalpha():
            freq[ord(char) - ord('A')] += 1
            total += 1
    
    return [f/total if total > 0 else 0 for f in freq]

def cryptoanalysis(ciphertext):
    """
    Cryptanalysis for Vigenère Cipher
    """
    results = []
    
    # Find probable key length
    key_length = find_key_length(ciphertext)
    
    clean_ciphertext = prepare_text(ciphertext)
    
    # Split into columns
    columns = [''] * key_length
    for i, char in enumerate(clean_ciphertext):
        columns[i % key_length] += char
    
    # English letter frequencies (approximate)
    english_freq = [0.082, 0.015, 0.028, 0.043, 0.127, 0.022, 0.020, 
                   0.061, 0.070, 0.002, 0.008, 0.040, 0.024, 0.067, 
                   0.075, 0.019, 0.001, 0.060, 0.063, 0.091, 0.028, 
                   0.010, 0.023, 0.001, 0.020, 0.001]
    
    key = ''
    for col in columns:
        max_correlation = 0
        best_shift = 0
        
        for shift in range(26):
            correlation = 0
            # Shift the column and analyze frequency
            shifted_text = ''.join(chr((ord(c) - ord('A') - shift) % 26 + ord('A')) for c in col)
            shifted_freq = frequency_analysis(shifted_text)
            
            for i in range(26):
                correlation += shifted_freq[i] * english_freq[i]
            
            if correlation > max_correlation:
                max_correlation = correlation
                best_shift = shift
        
        key += chr(best_shift + ord('A'))
    
    plaintext = decrypt(ciphertext, key)
    results.append((key, plaintext))
    
    return results

def mathematical_proof():
    """
    Mathematical Proof for Vigenère Cipher
    """
    proof = """
    MATHEMATICAL PROOF FOR VIGENÈRE CIPHER:
    
    Let:
    P = P₁P₂...Pₙ (plaintext)
    K = K₁K₂...Kₘ (key repeated)
    E(Pᵢ) = (Pᵢ + Kᵢ mod m) mod 26
    
    Decryption:
    D(Cᵢ) = (Cᵢ - Kᵢ mod m) mod 26
    
    Proof that D(E(Pᵢ)) = Pᵢ:
    D(E(Pᵢ)) = D((Pᵢ + Kᵢ mod m) mod 26)
             = ((Pᵢ + Kᵢ mod m) mod 26 - Kᵢ mod m) mod 26
             = (Pᵢ + Kᵢ mod m - Kᵢ mod m) mod 26
             = Pᵢ mod 26
             = Pᵢ
    
    Similarly:
    E(D(Cᵢ)) = E((Cᵢ - Kᵢ mod m) mod 26)
             = ((Cᵢ - Kᵢ mod m) mod 26 + Kᵢ mod m) mod 26
             = (Cᵢ - Kᵢ mod m + Kᵢ mod m) mod 26
             = Cᵢ mod 26
             = Cᵢ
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