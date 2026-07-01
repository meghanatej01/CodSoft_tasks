import random
import sys

class RockPaperScissors:
    def __init__(self):
        self.user_score = 0
        self.computer_score = 0
        self.moves = ['rock', 'paper', 'scissors']
        self.move_emojis = {
            'rock': '🪨',
            'paper': '📄',
            'scissors': '✂️'
        }
        self.win_conditions = {
            'rock': 'scissors',
            'scissors': 'paper',
            'paper': 'rock'
        }

    def get_computer_move(self):
        """Generate a random move for the computer."""
        return random.choice(self.moves)

    def determine_winner(self, user_move, computer_move):
        """Determine the winner based on the moves."""
        if user_move == computer_move:
            return 'tie'
        elif self.win_conditions[user_move] == computer_move:
            return 'win'
        else:
            return 'lose'

    def display_score(self):
        """Display the current scores."""
        print("\n" + "="*50)
        print(f"🏆 SCOREBOARD")
        print(f"🧑 You: {self.user_score}  |  🤖 Computer: {self.computer_score}")
        print("="*50 + "\n")

    def display_moves(self, user_move, computer_move):
        """Display the moves made by both players."""
        print(f"\n🧑 You chose: {self.move_emojis[user_move]} {user_move.title()}")
        print(f"🤖 Computer chose: {self.move_emojis[computer_move]} {computer_move.title()}")

    def display_result(self, result):
        """Display the result of the round."""
        messages = {
            'win': '🎉 You win this round!',
            'lose': '😵 Computer wins this round!',
            'tie': "🤝 It's a tie!"
        }
        print(f"\n{messages[result]}")

    def play_round(self):
        """Play a single round of the game."""
        # Get user input
        while True:
            print("\nChoose your move:")
            print("1. Rock 🪨")
            print("2. Paper 📄")
            print("3. Scissors ✂️")
            print("4. Quit game ❌")
            
            try:
                choice = input("\nEnter your choice (1-4): ").strip()
                
                if choice == '4':
                    return False
                
                choice_map = {
                    '1': 'rock',
                    '2': 'paper',
                    '3': 'scissors'
                }
                
                if choice not in choice_map:
                    print("❌ Invalid choice! Please enter 1, 2, 3, or 4.")
                    continue
                
                user_move = choice_map[choice]
                break
                
            except KeyboardInterrupt:
                print("\n\n👋 Thanks for playing! Goodbye!")
                sys.exit(0)
            except Exception as e:
                print(f"❌ An error occurred: {e}")
                continue

        # Computer's move
        computer_move = self.get_computer_move()
        
        # Determine winner
        result = self.determine_winner(user_move, computer_move)
        
        # Update scores
        if result == 'win':
            self.user_score += 1
        elif result == 'lose':
            self.computer_score += 1
        
        # Display results
        self.display_moves(user_move, computer_move)
        self.display_result(result)
        self.display_score()
        
        return True

    def reset_scores(self):
        """Reset the scores to zero."""
        self.user_score = 0
        self.computer_score = 0
        print("\n🔄 Scores have been reset!")

    def play_again_prompt(self):
        """Ask the user if they want to play another round."""
        while True:
            print("\nWould you like to play another round?")
            choice = input("Enter 'yes' to continue, 'no' to quit, or 'reset' to reset scores: ").strip().lower()
            
            if choice == 'yes':
                return True
            elif choice == 'no':
                return False
            elif choice == 'reset':
                self.reset_scores()
                return True
            else:
                print("❌ Invalid input. Please enter 'yes', 'no', or 'reset'.")

    def run_game(self):
        """Main game loop."""
        print("="*50)
        print("🎮 WELCOME TO ROCK-PAPER-SCISSORS! 🎮")
        print("="*50)
        print("\n📖 Instructions:")
        print("- Choose Rock 🪨, Paper 📄, or Scissors ✂️")
        print("- Rock beats Scissors, Scissors beats Paper, Paper beats Rock")
        print("- Type '4' at any time to quit the game")
        print("- Scores are tracked across multiple rounds")
        print("\nLet's begin!\n")
        
        playing = True
        
        while playing:
            try:
                # Play a round
                continue_playing = self.play_round()
                
                if not continue_playing:
                    print("\n👋 Thanks for playing! Final scores:")
                    self.display_score()
                    print("🎮 Game Over!")
                    break
                
                # Ask if user wants to continue
                playing = self.play_again_prompt()
                
            except KeyboardInterrupt:
                print("\n\n👋 Thanks for playing! Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ An unexpected error occurred: {e}")
                print("🔄 Restarting the game...")
                continue

    def play_against_computer(self):
        """Alternative method to play a single round quickly."""
        print("\n" + "="*50)
        print("⚡ QUICK PLAY MODE ⚡")
        print("="*50)
        
        while True:
            print("\nEnter your move:")
            print("   r - Rock 🪨")
            print("   p - Paper 📄")
            print("   s - Scissors ✂️")
            print("   q - Quit")
            print("   reset - Reset scores")
            
            choice = input("\nYour move: ").strip().lower()
            
            if choice == 'q':
                print("\n👋 Thanks for playing! Final scores:")
                self.display_score()
                print("🎮 Game Over!")
                break
            elif choice == 'reset':
                self.reset_scores()
                continue
            
            move_map = {
                'r': 'rock',
                'p': 'paper',
                's': 'scissors'
            }
            
            if choice not in move_map:
                print("❌ Invalid input! Please enter 'r', 'p', 's', 'q', or 'reset'.")
                continue
            
            user_move = move_map[choice]
            computer_move = self.get_computer_move()
            result = self.determine_winner(user_move, computer_move)
            
            if result == 'win':
                self.user_score += 1
            elif result == 'lose':
                self.computer_score += 1
            
            self.display_moves(user_move, computer_move)
            self.display_result(result)
            self.display_score()

def main():
    """Main function to run the game."""
    game = RockPaperScissors()
    
    print("\n🎮 Select game mode:")
    print("1. Standard Mode (full menu)")
    print("2. Quick Play Mode (type single letters)")
    
    while True:
        try:
            mode = input("\nEnter your choice (1 or 2): ").strip()
            
            if mode == '1':
                game.run_game()
                break
            elif mode == '2':
                game.play_against_computer()
                break
            else:
                print("❌ Invalid choice! Please enter 1 or 2.")
                continue
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"❌ An error occurred: {e}")
            continue

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        sys.exit(1)