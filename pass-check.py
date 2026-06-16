import re
import hashlib
import getpass

class PasswordChecker:
    def __init__(self):
        self.common_passwords = [
            'password', '123456', '12345678', 'qwerty', 'abc123',
            'monkey', 'letmein', 'dragon', '111111', 'master',
            'sunshine', 'princess', 'admin', 'welcome', 'password123'
        ]
    
    def check_length(self, password):
        length = len(password)
        if length < 8:
            return 0, "Too short (minimum 8 characters)"
        elif length < 12:
            return 1, "Good length"
        else:
            return 2, "Excellent length"
    
    def check_complexity(self, password):
        score = 0
        details = []
        
    
        if re.search(r'[A-Z]', password):
            score += 1
            details.append("Has uppercase")
        else:
            details.append("Missing uppercase")
        
    
        if re.search(r'[a-z]', password):
            score += 1
            details.append("Has lowercase")
        else:
            details.append("Missing lowercase")
        
        if re.search(r'[0-9]', password):
            score += 1
            details.append("Has numbers")
        else:
            details.append("Missing numbers")

        if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            score += 1
            details.append("Has special characters")
        else:
            details.append("Missing special characters")
        
        return score, details
    
    def check_common_password(self, password):
        """Check against list of common passwords"""
        if password.lower() in self.common_passwords:
            return True, "This is a commonly used password!"
        return False, "Not in common password list"
    
    def calculate_entropy(self, password):
        """Calculate password entropy (measure of randomness)"""
        import math
        
        charset_size = 0
        if re.search(r'[a-z]', password):
            charset_size += 26
        if re.search(r'[A-Z]', password):
            charset_size += 26
        if re.search(r'[0-9]', password):
            charset_size += 10
        if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            charset_size += 32
        
        if charset_size == 0:
            return 0
        
        entropy = len(password) * math.log2(charset_size)
        return entropy
    
    def hash_password(self, password):
        salt = "random_salt_here"  
        hash_object = hashlib.sha256((password + salt).encode())
        return hash_object.hexdigest()
    
    def evaluate(self, password):
        """Main evaluation function"""
        print("\n" + "="*50)
        print("PASSWORD STRENGTH ANALYSIS")
        print("="*50)
        
        length_score, length_msg = self.check_length(password)
        complexity_score, complexity_details = self.check_complexity(password)
        is_common, common_msg = self.check_common_password(password)
        entropy = self.calculate_entropy(password)
        
        total_score = length_score + complexity_score
        
        
        print(f"\n Password: {'*' * len(password)}")
        print(f" Length: {len(password)} characters - {length_msg}")
        print(f" Complexity:")
        for detail in complexity_details:
            print(f" • {detail}")
        print(f"  Common Password Check: {common_msg}")
        print(f" Entropy Score: {entropy:.2f} bits")
        
        # Generate hash (demonstration)
        hashed = self.hash_password(password)
        print(f" SHA-256 Hash: {hashed[:20]}... (truncated)")
        
        # Final verdict
        print("\n" + "-"*50)
        print("FINAL VERDICT:")
        
        if is_common:
            print(" WEAK - This is a commonly used password!")
        elif total_score >= 5 and entropy > 40:
            print(" STRONG - This is a secure password!")
        elif total_score >= 3 and entropy > 25:
            print(" MODERATE - Consider adding more variety")
        else:
            print(" WEAK - Password is too simple or short")
        
        print("-"*50)
        
        
        print("\n RECOMMENDATIONS:")
        if total_score < 4:
            print("• Use at least 12 characters")
            print("• Include uppercase, lowercase, numbers, and special characters")
            print("• Avoid common words or personal information")
        if is_common:
            print("• Don't use common passwords - use a password manager")
        
        return total_score, entropy

def main():
    print("\nPASSWORD STRENGTH CHECKER 🔒")
    print("A Cybersecurity Tool")
    print("="*50)
    
    checker = PasswordChecker()
    
    while True:
        print("\nOptions:")
        print("1. Check a password")
        print("2. Exit")
        
        choice = input("\nEnter your choice (1 or 2): ")
        
        if choice == '1':
            password = getpass.getpass("Enter password to check: ")
            checker.evaluate(password)
            
        elif choice == '2':
            print("Goodbye! Stay secure! 🔒")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()