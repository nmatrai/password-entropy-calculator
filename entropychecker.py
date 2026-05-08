#!/usr/bin/env python3

import math
import string
import hashlib
import getpass

def calculate_entropy(password: str) -> float:
    """
    Calculates the bits of entropy for a given password based on its 
    length and the complexity of its character pool.
    """
    if not password:
        return 0.0

    pool_size = 0
    
    # Determine the character pool size based on character types present
    if any(c.islower() for c in password):
        pool_size += 26
    if any(c.isupper() for c in password):
        pool_size += 26
    if any(c.isdigit() for c in password):
        pool_size += 10
    if any(c in string.punctuation for c in password):
        pool_size += len(string.punctuation) # Usually 32 characters
    if any(c == ' ' for c in password):
        pool_size += 1
        
    # Fallback for extended unicode/special characters not caught above
    if pool_size == 0:
        pool_size = 256 

    # Calculate Shannon entropy: Length * log2(Pool Size)
    entropy = len(password) * math.log2(pool_size)
    return entropy

def generate_hash(password: str) -> str:
    """
    Generates a SHA-256 hash of the password to allow the user 
    to discriminate between inputs without storing plaintext.
    """
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def main():
    print("🔒 Password Entropy & Hash Calculator")
    print("-" * 40)
    
    try:
        # Prompt securely without echoing the characters
        password = getpass.getpass("Enter the password to analyze: ")
    except KeyboardInterrupt:
        print("\nOperation cancelled.")
        return

    if not password:
        print("Error: Empty password provided.")
        return

    # Process data
    entropy = calculate_entropy(password)
    pwd_hash = generate_hash(password)

    # Determine general strength classification
    if entropy < 50:
        strength = "Weak (Susceptible to fast cracking)"
    elif entropy < 80:
        strength = "Moderate (Reasonably secure)"
    else:
        strength = "Strong (Highly resistant to brute-force)"

    # Output results
    print("\n📊 Results")
    print("-" * 40)
    print(f"SHA-256 Hash : {pwd_hash}")
    print(f"Bits Entropy : {entropy:.2f} bits")
    print(f"Strength     : {strength}")
    print("-" * 40)

if __name__ == "__main__":
    main()
