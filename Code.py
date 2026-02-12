import logging
import hashlib
import random
import string
import itertools
import math
import os
import json

# Install reportlab if not present
try:
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas
except ImportError:
    os.system('pip install reportlab')
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas

# Initialize logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def generate_dictionary(min_length=3, max_length=4):
    """Generates a small dictionary. Note: max_length=8 is too large for Colab RAM."""
    characters = string.ascii_lowercase + string.digits
    dictionary = []
    for length in range(min_length, max_length + 1):
        for combination in itertools.product(characters, repeat=length):
            dictionary.append(''.join(combination))
    return dictionary

def brute_force(hash_value, dictionary):
    """Checks a SHA-256 hash against a dictionary."""
    for word in dictionary:
        hashed_word = hashlib.sha256(word.encode()).hexdigest()
        if hashed_word == hash_value:
            return word
    return None

def calculate_entropy(password):
    """Calculates password strength using Shannon Entropy."""
    if not password: return 0
    charset_size = 0
    if any(c.islower() for c in password): charset_size += 26
    if any(c.isupper() for c in password): charset_size += 26
    if any(c.isdigit() for c in password): charset_size += 10
    if any(c in string.punctuation for c in password): charset_size += 32
    
    entropy = math.log2(charset_size) * len(password)
    return round(entropy, 2)

def generate_pdf_report(filename, data):
    """Generates a PDF Audit Report."""
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    c.setFont("Helvetica-Bold", 16)
    c.drawString(30, height - 50, "Cybersecurity Password Audit Report")
    
    c.setFont("Helvetica", 12)
    y = height - 80
    for line in data:
        c.drawString(30, y, line)
        y -= 20
        if y < 50: 
            c.showPage()
            y = height - 50
    c.save()
    print(f"Report saved as {filename}")

def run_toolkit():
    print("=== Password Policy Toolkit (Colab Edition) ===")
    user_pass = input("Enter a password to test: ")
    
    # Analyze Strength
    entropy = calculate_entropy(user_pass)
    strength = "Strong" if entropy > 60 else "Weak"
    print(f"Entropy: {entropy} bits ({strength})")

    # Simulate Hash Storage
    target_hash = hashlib.sha256(user_pass.encode()).hexdigest()
    print(f"SHA-256 Hash: {target_hash}")

    # Brute Force Simulation
    print("\nStarting Brute Force Simulation (length 3-4)...")
    test_dict = generate_dictionary(3, 3) 
    result = brute_force(target_hash, test_dict)
    
    if result:
        print(f"CRACKED! The password is: {result}")
    else:
        print("Password not found in short-length dictionary (this is good!).")

    # Generate Report
    report_content = [
        f"Audit Date: 2026-02-09",
        f"Target Password: {user_pass}",
        f"Entropy Score: {entropy}",
        f"Strength Assessment: {strength}",
        f"Hash Analyzed: {target_hash}"
    ]
    generate_pdf_report("audit_report.pdf", report_content)

run_toolkit()