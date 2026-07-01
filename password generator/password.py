import random
import string
import sys

class PasswordGenerator:
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
    def get_user_input(self):
        """Get password length and complexity preferences from user"""
        try:
            
            while True:
                try:
                    length = int(input("Enter desired password length (minimum 4): "))
                    if length < 4:
                        print("Password length must be at least 4 characters.")
                        continue
                    break
                except ValueError:
                    print("Please enter a valid number.")
            
            
            print("\nSelect password complexity:")
            print("1. Numbers only")
            print("2. Letters only (lowercase)")
            print("3. Letters (mixed case)")
            print("4. Letters + Numbers")
            print("5. Letters + Numbers + Symbols (Strong)")
            
            while True:
                try:
                    choice = int(input("\nEnter your choice (1-5): "))
                    if 1 <= choice <= 5:
                        break
                    print("Please enter a number between 1 and 5.")
                except ValueError:
                    print("Please enter a valid number.")
            
            return length, choice
            
        except KeyboardInterrupt:
            print("\n\nPassword generation cancelled.")
            sys.exit(0)
    
    def generate_password(self, length, choice):
        """Generate password based on length and complexity choice"""
        
        if choice == 1:
            characters = self.digits
            description = "Numbers only"
        elif choice == 2:
            characters = self.lowercase
            description = "Lowercase letters only"
        elif choice == 3:
            characters = self.lowercase + self.uppercase
            description = "Mixed case letters"
        elif choice == 4:
            characters = self.lowercase + self.uppercase + self.digits
            description = "Letters and numbers"
        elif choice == 5:
            characters = self.lowercase + self.uppercase + self.digits + self.symbols
            description = "Letters, numbers, and symbols"
        else:
            
            characters = self.lowercase + self.uppercase + self.digits + self.symbols
            description = "Letters, numbers, and symbols"
        
        password = ''.join(random.choice(characters) for _ in range(length))
        
        return password, description
    
    def check_password_strength(self, password):
        """Evaluate password strength"""
        score = 0
        checks = []
        
        if len(password) >= 12:
            score += 2
            checks.append("✅ Good length (12+ characters)")
        elif len(password) >= 8:
            score += 1
            checks.append("⚠️  Moderate length (8-11 characters)")
        else:
            checks.append("❌ Short length (less than 8 characters)")
        
        if any(c.islower() for c in password):
            score += 1
            checks.append("✅ Contains lowercase letters")
        else:
            checks.append("❌ No lowercase letters")
            
        if any(c.isupper() for c in password):
            score += 1
            checks.append("✅ Contains uppercase letters")
        else:
            checks.append("❌ No uppercase letters")
            
        if any(c.isdigit() for c in password):
            score += 1
            checks.append("✅ Contains numbers")
        else:
            checks.append("❌ No numbers")
            
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            score += 1
            checks.append("✅ Contains symbols")
        else:
            checks.append("❌ No symbols")
        
        if score >= 6:
            strength = "💪 STRONG"
        elif score >= 4:
            strength = "🔶 MEDIUM"
        else:
            strength = "🔴 WEAK"
        
        return strength, checks
    
    def run(self):
        """Main application loop"""
        print("\n" + "="*50)
        print("🔐  PYTHON PASSWORD GENERATOR  🔐")
        print("="*50)
        
        while True:
            print("\n" + "-"*50)
            
            length, choice = self.get_user_input()
            
            password, description = self.generate_password(length, choice)
            
            print("\n" + "="*50)
            print("📋 GENERATED PASSWORD")
            print("="*50)
            print(f"Type: {description}")
            print(f"Length: {length} characters")
            print(f"\n🔑 Password: {password}")
            
            strength, checks = self.check_password_strength(password)
            print(f"\n💡 Strength: {strength}")
            
            print("\n📊 Password Analysis:")
            for check in checks:
                print(f"  {check}")
            
            print("\n" + "-"*50)
            again = input("Generate another password? (y/n): ").lower().strip()
            if again != 'y':
                print("\nThank you for using the Password Generator! 👋")
                break

def simple_password_generator():
    """Simple version for quick password generation"""
    print("\n🔐 Simple Password Generator")
    print("-" * 30)
    
    try:
        length = int(input("Enter password length: "))
        if length < 4:
            print("Setting minimum length to 4")
            length = 4
        
        chars = string.ascii_letters + string.digits + "!@#$%^&*()"
        password = ''.join(random.choice(chars) for _ in range(length))
        
        print(f"\nGenerated Password: {password}")
        
    except ValueError:
        print("Please enter a valid number.")
    except KeyboardInterrupt:
        print("\n\nCancelled.")

if __name__ == "__main__":
    try:
        print("\nPassword Generator Options:")
        print("1. Full-featured generator (with complexity options)")
        print("2. Quick simple generator")
        
        choice = input("\nSelect option (1 or 2): ").strip()
        
        if choice == "2":
            simple_password_generator()
        else:
            # Run the full-featured version
            generator = PasswordGenerator()
            generator.run()
            
    except KeyboardInterrupt:
        print("\n\nGoodbye! 👋")
    except Exception as e:
        print(f"\nAn error occurred: {e}")