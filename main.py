import os
import addition_cipher
import multiplication_cipher
import affine_cipher
import autokey_cipher
import vigenere_cipher
import hill_cipher
import playfair_cipher

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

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
    print("8. Clear Screen")
    print("9. Exit")
    print(" " * 45 + "By: M7")
    print("="*60)

def get_choice():
    try:
        choice = int(input("\nChoose algorithm (1-9): "))
        return choice
    except ValueError:
        print("Please enter a valid number!")
        input("Press Enter to continue...")
        return None

def get_multiplication_key_type():
    """Ask user if they want single key or interval"""
    print("\nMultiplication Cipher Options:")
    print("1. Single Key")
    print("2. Interval Keys")
    
    while True:
        try:
            choice = int(input("Choose key type (1-2): "))
            if choice in [1, 2]:
                return choice
            else:
                print("Please enter 1 or 2")
        except ValueError:
            print("Please enter a valid number!")

def get_valid_multiplication_key():
    """Get a valid multiplication key from user"""
    valid_keys = multiplication_cipher.get_valid_keys()
    print(f"\nValid keys for Multiplication Cipher: {valid_keys}")
    
    while True:
        try:
            print()
            key = int(input("Enter key: "))
            if key in valid_keys:
                return key
            else:
                print(f"Invalid key! Please choose from: {valid_keys}")
        except ValueError:
            print("Please enter a valid number!")

def get_valid_multiplication_interval():
    """Get a valid multiplication key interval from user"""
    valid_keys = multiplication_cipher.get_valid_keys()
    print(f"\nValid keys for Multiplication Cipher: {valid_keys}")
    
    while True:
        try:
            print()
            start = int(input("Enter start key: "))
            end = int(input("Enter end key: "))
            
            valid_in_range = multiplication_cipher.get_valid_keys_in_range(start, end)
            if not valid_in_range:
                print(f"No valid keys in range [{start}, {end}]. Please try again.")
                continue
            
            print(f"Valid keys in range: {valid_in_range}")
            return (start, end)
        except ValueError:
            print("Please enter valid numbers!")

def get_valid_affine_keys():
    """Get valid affine keys from user"""
    valid_a_keys = multiplication_cipher.get_valid_keys()
    print(f"\nValid keys for 'a' in Affine Cipher: {valid_a_keys}")
    
    while True:
        try:
            print()
            a = int(input("Enter key a: "))
            if a in valid_a_keys:
                break
            else:
                print(f"Invalid key for 'a'! Please choose from: {valid_a_keys}")
        except ValueError:
            print("Please enter a valid number!")
    
    while True:
        try:
            print()
            b = int(input("Enter key b (0-25): "))
            if 0 <= b <= 25:
                return a, b
            else:
                print("Key 'b' must be between 0 and 25!")
        except ValueError:
            print("Please enter a valid number!")

def show_cryptoanalysis_option():
    """Ask user if they want to see cryptoanalysis"""
    while True:
        print()
        choice = input("Show cryptoanalysis? (y/n): ").lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' or 'n'")

def show_mathematical_proof_option():
    """Ask user if they want to see mathematical proof"""
    while True:
        print()
        choice = input("Show mathematical proof? (y/n): ").lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' or 'n'")

def display_basic_results(title, encrypted, decrypted):
    """Display basic encryption/decryption results"""
    print("\n" + "="*60)
    print(f"           {title}")
    print("="*60)
    print(f"\n[+] Encrypted: {encrypted}")
    print(f"[+] Decrypted: {decrypted}")
    print("\n" + "="*60)

def display_cryptoanalysis(analysis, cipher_type):
    """Display cryptoanalysis results"""
    if not analysis:
        print("\nNo cryptoanalysis results available.")
        return
    
    print(f"\n" + "-"*50)
    print(f"   {cipher_type} CRYPTOANALYSIS RESULTS")
    print("-"*50)
    
    if cipher_type == "ADDITION":
        for k, plain in analysis[:10]:
            print(f"   Key {k:2d}: {plain}")
    
    elif cipher_type == "MULTIPLICATION":
        # Show all keys with status - now all items have 3 values
        for key, plain, status in analysis:
            if status == "Valid":
                print(f"   Key {key:2d} [VALID]: {plain}")
            else:
                print(f"   Key {key:2d} [INVALID]: {plain}")
    
    elif cipher_type == "AFFINE":
        for a_val, b_val, plain in analysis[:10]:
            print(f"   Key a={a_val}, b={b_val}: {plain}")
    
    elif cipher_type == "AUTOKEY":
        for k, plain in analysis[:10]:
            print(f"   Key '{k}': {plain}")
    
    elif cipher_type == "VIGENERE":
        for k, plain in analysis:
            print(f"   Suggested key '{k}': {plain}")
    
    elif cipher_type == "HILL":
        for key_mat, plain in analysis[:5]:
            print(f"   Key matrix: {key_mat}")
            print(f"   Decrypted:  {plain}\n")
    
    elif cipher_type == "PLAYFAIR":
        # Show all numeric keys 0-25
        for key_num, plain in analysis:
            print(f"   Key {key_num:2d} ({(chr(key_num + ord('A')))}): {plain}")
    
    print("-"*50)

def main():
    clear_screen()
    print("Welcome to Advanced Encryption System!")
    
    while True:
        display_menu()
        choice = get_choice()
        
        if choice is None:
            continue
            
        if choice == 8:
            clear_screen()
            print("Screen cleared!")
            continue
            
        if choice == 9:
            print("Thank you for using the system. Goodbye!")
            break
            
        if choice < 1 or choice > 7:
            print("Invalid choice! Please choose from 1 to 9")
            input("Press Enter to continue...")
            continue
        
        clear_screen()
        print("\n" + "="*60)
        print("           ENCRYPTION INPUT")
        print("="*60)
        print()
        text = input("Enter text: ")
        
        if not text.strip():
            print("Text cannot be empty!")
            input("Press Enter to continue...")
            continue
            
        try:
            if choice == 1:
                clear_screen()
                print("\n" + "="*60)
                print("           ADDITION CIPHER")
                print("="*60)
                print()
                key = int(input("Enter key (integer): "))
                print()
                
                encrypted = addition_cipher.encrypt(text, key)
                decrypted = addition_cipher.decrypt(encrypted, key)
                
                display_basic_results("ADDITION CIPHER RESULTS", encrypted, decrypted)
                
                if show_cryptoanalysis_option():
                    analysis = addition_cipher.cryptoanalysis(encrypted)
                    display_cryptoanalysis(analysis, "ADDITION")
                
                if show_mathematical_proof_option():
                    print("\n" + "-"*50)
                    print("   MATHEMATICAL PROOF")
                    print("-"*50)
                    print(addition_cipher.mathematical_proof())
                    print("-"*50)
                
            elif choice == 2:
                clear_screen()
                print("\n" + "="*60)
                print("           MULTIPLICATION CIPHER")
                print("="*60)
                
                key_type = get_multiplication_key_type()
                
                if key_type == 1:
                    # Single key
                    key = get_valid_multiplication_key()
                    print()
                    
                    encrypted = multiplication_cipher.encrypt(text, key)
                    decrypted = multiplication_cipher.decrypt(encrypted, key)
                    
                    display_basic_results("MULTIPLICATION CIPHER RESULTS", encrypted, decrypted)
                    
                    if show_cryptoanalysis_option():
                        analysis = multiplication_cipher.cryptoanalysis(encrypted)
                        display_cryptoanalysis(analysis, "MULTIPLICATION")
                
                else:
                    # Interval keys
                    key_interval = get_valid_multiplication_interval()
                    print()
                    
                    encrypted = multiplication_cipher.encrypt(text, key_interval)
                    decrypted = multiplication_cipher.decrypt(encrypted, key_interval)
                    
                    display_basic_results("INTERVAL MULTIPLICATION CIPHER RESULTS", encrypted, decrypted)
                    
                    if show_cryptoanalysis_option():
                        start, end = key_interval
                        analysis = multiplication_cipher.cryptoanalysis_interval(encrypted, start, end)
                        display_cryptoanalysis(analysis, "MULTIPLICATION")
                
                if show_mathematical_proof_option():
                    print("\n" + "-"*50)
                    print("   MATHEMATICAL PROOF")
                    print("-"*50)
                    print(multiplication_cipher.mathematical_proof())
                    print("-"*50)
                
            elif choice == 3:
                clear_screen()
                print("\n" + "="*60)
                print("           AFFINE CIPHER")
                print("="*60)
                a, b = get_valid_affine_keys()
                print()
                
                encrypted = affine_cipher.encrypt(text, a, b)
                decrypted = affine_cipher.decrypt(encrypted, a, b)
                
                display_basic_results("AFFINE CIPHER RESULTS", encrypted, decrypted)
                
                if show_cryptoanalysis_option():
                    analysis = affine_cipher.cryptoanalysis(encrypted)
                    display_cryptoanalysis(analysis, "AFFINE")
                
                if show_mathematical_proof_option():
                    print("\n" + "-"*50)
                    print("   MATHEMATICAL PROOF")
                    print("-"*50)
                    print(affine_cipher.mathematical_proof())
                    print("-"*50)
                
            elif choice == 4:
                clear_screen()
                print("\n" + "="*60)
                print("           AUTOKEY CIPHER")
                print("="*60)
                print()
                key = input("Enter initial key: ")
                print()
                
                encrypted = autokey_cipher.encrypt(text, key)
                decrypted = autokey_cipher.decrypt(encrypted, key)
                
                display_basic_results("AUTOKEY CIPHER RESULTS", encrypted, decrypted)
                
                if show_cryptoanalysis_option():
                    print()
                    known_start = input("Enter known plaintext start (optional): ")
                    analysis = autokey_cipher.cryptoanalysis(encrypted, known_start)
                    display_cryptoanalysis(analysis, "AUTOKEY")
                
                if show_mathematical_proof_option():
                    print("\n" + "-"*50)
                    print("   MATHEMATICAL PROOF")
                    print("-"*50)
                    print(autokey_cipher.mathematical_proof())
                    print("-"*50)
                
            elif choice == 5:
                clear_screen()
                print("\n" + "="*60)
                print("           VIGENÈRE CIPHER")
                print("="*60)
                print()
                key = input("Enter key: ")
                print()
                
                encrypted = vigenere_cipher.encrypt(text, key)
                decrypted = vigenere_cipher.decrypt(encrypted, key)
                
                display_basic_results("VIGENÈRE CIPHER RESULTS", encrypted, decrypted)
                
                if show_cryptoanalysis_option():
                    analysis = vigenere_cipher.cryptoanalysis(encrypted)
                    display_cryptoanalysis(analysis, "VIGENERE")
                
                if show_mathematical_proof_option():
                    print("\n" + "-"*50)
                    print("   MATHEMATICAL PROOF")
                    print("-"*50)
                    print(vigenere_cipher.mathematical_proof())
                    print("-"*50)
                
            elif choice == 6:
                clear_screen()
                print("\n" + "="*60)
                print("           HILL CIPHER")
                print("="*60)
                print()
                size = int(input("Enter matrix size (2 for 2x2, 3 for 3x3, etc.): "))
                print(f"\nEnter {size}x{size} matrix elements (row by row):")
                key_matrix = []
                for i in range(size):
                    print()
                    row = list(map(int, input(f"Row {i+1}: ").split()))
                    if len(row) != size:
                        raise ValueError(f"Must enter {size} numbers per row")
                    key_matrix.append(row)
                print()
                
                encrypted = hill_cipher.encrypt(text, key_matrix)
                decrypted = hill_cipher.decrypt(encrypted, key_matrix)
                
                display_basic_results("HILL CIPHER RESULTS", encrypted, decrypted)
                
                if show_cryptoanalysis_option():
                    print()
                    known_plain = input("Enter known plaintext for cryptoanalysis (optional): ")
                    analysis = hill_cipher.cryptoanalysis(encrypted, known_plain)
                    display_cryptoanalysis(analysis, "HILL")
                
                if show_mathematical_proof_option():
                    print("\n" + "-"*50)
                    print("   MATHEMATICAL PROOF")
                    print("-"*50)
                    print(hill_cipher.mathematical_proof())
                    print("-"*50)
                
            elif choice == 7:
                clear_screen()
                print("\n" + "="*60)
                print("           PLAYFAIR CIPHER")
                print("="*60)
                print()
                key = input("Enter key: ")
                
                if not key.strip():
                    key = "DEFAULTKEY"
                    print("\nNote: Using default key 'DEFAULTKEY'")
                
                print()
                show_details = input("Show Playfair matrix and detailed encryption steps? (y/n): ").lower().startswith('y')
                print()
                
                encrypted = playfair_cipher.encrypt(text, key, show_matrix=show_details, show_steps=show_details)
                decrypted = playfair_cipher.decrypt(encrypted, key, show_matrix=False)
                
                display_basic_results("PLAYFAIR CIPHER RESULTS", encrypted, decrypted)
                
                if show_cryptoanalysis_option():
                    print()
                    known_plain = input("Enter known plaintext for cryptoanalysis (optional): ")
                    analysis = playfair_cipher.cryptoanalysis(encrypted, known_plain)
                    display_cryptoanalysis(analysis, "PLAYFAIR")
                
                if show_mathematical_proof_option():
                    print("\n" + "-"*50)
                    print("   MATHEMATICAL PROOF")
                    print("-"*50)
                    print(playfair_cipher.mathematical_proof())
                    print("-"*50)
                
        except Exception as e:
            print("\n" + "="*60)
            print("           ERROR")
            print("="*60)
            print(f"\n[!] Error: {e}")
            print("\n" + "="*60)
            input("\nPress Enter to continue...")
            continue

        input("\nPress Enter to return to main menu...")
        clear_screen()

if __name__ == "__main__":
    main()