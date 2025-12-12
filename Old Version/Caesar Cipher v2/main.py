import addition_cipher
import multiplication_cipher
import affine_cipher
import autokey_cipher
import vigenere_cipher
import hill_cipher
import playfair_cipher

def display_menu():
    print("\n" + "="*60)
    print("           ADVANCED ENCRYPTION SYSTEM")
    print("="*60)
    print("1. Addition Cipher (Caesar Cipher)")
    print("2. Multiplication Cipher")
    print("3. Affine Cipher")
    print("4. Autokey Cipher")
    print("5. Vigenère Cipher")
    print("6. Hill Cipher")
    print("7. Playfair Cipher")
    print("8. Exit")
    print("="*60)

def get_choice():
    try:
        choice = int(input("Choose algorithm (1-8): "))
        return choice
    except ValueError:
        print("Please enter a valid number!")
        return None

def get_valid_multiplication_key():
    """Get a valid multiplication key from user"""
    valid_keys = multiplication_cipher.get_valid_keys()
    print(f"Valid keys for Multiplication Cipher: {valid_keys}")
    
    while True:
        try:
            key = int(input("Enter key: "))
            if key in valid_keys:
                return key
            else:
                print(f"Invalid key! Please choose from: {valid_keys}")
        except ValueError:
            print("Please enter a valid number!")

def get_valid_affine_keys():
    """Get valid affine keys from user"""
    valid_a_keys = multiplication_cipher.get_valid_keys()
    print(f"Valid keys for 'a' in Affine Cipher: {valid_a_keys}")
    
    while True:
        try:
            a = int(input("Enter key a: "))
            if a in valid_a_keys:
                break
            else:
                print(f"Invalid key for 'a'! Please choose from: {valid_a_keys}")
        except ValueError:
            print("Please enter a valid number!")
    
    while True:
        try:
            b = int(input("Enter key b (0-25): "))
            if 0 <= b <= 25:
                return a, b
            else:
                print("Key 'b' must be between 0 and 25!")
        except ValueError:
            print("Please enter a valid number!")

def main():
    print("Welcome to Advanced Encryption System!")
    
    while True:
        display_menu()
        choice = get_choice()
        
        if choice is None:
            continue
            
        if choice == 8:
            print("Thank you for using the system. Goodbye!")
            break
            
        if choice < 1 or choice > 7:
            print("Invalid choice! Please choose from 1 to 8")
            continue
        
        text = input("Enter text: ")
        
        if not text.strip():
            print("Text cannot be empty!")
            continue
            
        try:
            if choice == 1:
                key = int(input("Enter key (integer): "))
                encrypted = addition_cipher.encrypt(text, key)
                print(f"\n[+] Encrypted: {encrypted}")
                decrypted = addition_cipher.decrypt(encrypted, key)
                print(f"[+] Decrypted: {decrypted}")
                
                print("\n[~] Cryptoanalysis (first 5 keys):")
                analysis = addition_cipher.cryptoanalysis(encrypted)
                for k, plain in analysis[:5]:
                    print(f"   Key {k:2d}: {plain}")
                
                print("\n[~] Mathematical Proof:")
                print(addition_cipher.mathematical_proof())
                
            elif choice == 2:
                key = get_valid_multiplication_key()
                encrypted = multiplication_cipher.encrypt(text, key)
                print(f"\n[+] Encrypted: {encrypted}")
                decrypted = multiplication_cipher.decrypt(encrypted, key)
                print(f"[+] Decrypted: {decrypted}")
                
                print("\n[~] Cryptoanalysis:")
                analysis = multiplication_cipher.cryptoanalysis(encrypted)
                for k, plain in analysis:
                    print(f"   Key {k:2d}: {plain}")
                
                print("\n[~] Mathematical Proof:")
                print(multiplication_cipher.mathematical_proof())
                
            elif choice == 3:
                a, b = get_valid_affine_keys()
                encrypted = affine_cipher.encrypt(text, a, b)
                print(f"\n[+] Encrypted: {encrypted}")
                decrypted = affine_cipher.decrypt(encrypted, a, b)
                print(f"[+] Decrypted: {decrypted}")
                
                print("\n[~] Cryptoanalysis (first 3 keys):")
                analysis = affine_cipher.cryptoanalysis(encrypted)
                for a_val, b_val, plain in analysis[:3]:
                    print(f"   Key a={a_val}, b={b_val}: {plain}")
                
                print("\n[~] Mathematical Proof:")
                print(affine_cipher.mathematical_proof())
                
            elif choice == 4:
                key = input("Enter initial key: ")
                encrypted = autokey_cipher.encrypt(text, key)
                print(f"\n[+] Encrypted: {encrypted}")
                decrypted = autokey_cipher.decrypt(encrypted, key)
                print(f"[+] Decrypted: {decrypted}")
                
                known_start = input("Enter known plaintext start (optional): ")
                print("\n[~] Cryptoanalysis:")
                analysis = autokey_cipher.cryptoanalysis(encrypted, known_start)
                for k, plain in analysis[:3]:
                    print(f"   Key '{k}': {plain}")
                
                print("\n[~] Mathematical Proof:")
                print(autokey_cipher.mathematical_proof())
                
            elif choice == 5:
                key = input("Enter key: ")
                encrypted = vigenere_cipher.encrypt(text, key)
                print(f"\n[+] Encrypted: {encrypted}")
                decrypted = vigenere_cipher.decrypt(encrypted, key)
                print(f"[+] Decrypted: {decrypted}")
                
                print("\n[~] Cryptoanalysis:")
                analysis = vigenere_cipher.cryptoanalysis(encrypted)
                for k, plain in analysis:
                    print(f"   Suggested key '{k}': {plain}")
                
                print("\n[~] Mathematical Proof:")
                print(vigenere_cipher.mathematical_proof())
                
            elif choice == 6:
                size = int(input("Enter matrix size (2 for 2x2, 3 for 3x3, etc.): "))
                print(f"Enter {size}x{size} matrix elements (row by row):")
                key_matrix = []
                for i in range(size):
                    row = list(map(int, input(f"Row {i+1}: ").split()))
                    if len(row) != size:
                        raise ValueError(f"Must enter {size} numbers per row")
                    key_matrix.append(row)
                
                encrypted = hill_cipher.encrypt(text, key_matrix)
                print(f"\n[+] Encrypted: {encrypted}")
                decrypted = hill_cipher.decrypt(encrypted, key_matrix)
                print(f"[+] Decrypted: {decrypted}")
                
                known_plain = input("Enter known plaintext for cryptoanalysis (optional): ")
                print("\n[~] Cryptoanalysis (limited to 2x2 matrices):")
                analysis = hill_cipher.cryptoanalysis(encrypted, known_plain)
                for key_mat, plain in analysis[:3]:
                    print(f"   Key matrix: {key_mat}")
                    print(f"   Decrypted: {plain}")
                
                print("\n[~] Mathematical Proof:")
                print(hill_cipher.mathematical_proof())
                
            elif choice == 7:
                key = input("Enter key: ")
                encrypted = playfair_cipher.encrypt(text, key)
                print(f"\n[+] Encrypted: {encrypted}")
                decrypted = playfair_cipher.decrypt(encrypted, key)
                print(f"[+] Decrypted: {decrypted}")
                
                known_plain = input("Enter known plaintext for cryptoanalysis (optional): ")
                print("\n[~] Cryptoanalysis:")
                analysis = playfair_cipher.cryptoanalysis(encrypted, known_plain)
                for k, plain in analysis[:3]:
                    print(f"   Key '{k}': {plain}")
                
                print("\n[~] Mathematical Proof:")
                print(playfair_cipher.mathematical_proof())
                
        except Exception as e:
            print(f"[!] Error: {e}")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()