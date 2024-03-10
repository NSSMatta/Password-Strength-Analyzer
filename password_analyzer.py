import re
import argparse

def check_password_strength(password):
    score = 0
    feedback = []
    
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")
        
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Password should contain at least one uppercase letter.")
        
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Password should contain at least one lowercase letter.")
        
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Password should contain at least one number.")
        
    if re.search(r"[@_!#$%^&*()<>?/\\|}{~:]", password):
        score += 1
    else:
        feedback.append("Password should contain at least one special character.")
        
    return score, feedback

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Password Strength Analyzer")
    parser.add_argument("password", help="The password to check")
    args = parser.parse_args()
    
    score, feedback = check_password_strength(args.password)
    
    print(f"Password Strength Score: {score}/5")
    if score == 5:
        print("[+] Strong password!")
    elif score >= 3:
        print("[-] Moderate password.")
    else:
        print("[!] Weak password.")
        
    for msg in feedback:
        print(" ->", msg)
