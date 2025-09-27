import random
import time
import os

plane_frames = [
    """
      _
     -=\\`\\
 _.-'     \\
'-. ._    /
   `-._\\_/
    """,
    """
      _
   -=\\`\\
 _.-'    \\
'-. ._   /
   `-._\\_/
    """,
    """
      _
   -=\\`\\
 _.-'     \\
'-. ._    /
   `-._\\_/

    """
]

def clear():
    """Clear terminal screen"""
    os.system('clear')

def show_plane(multiplier):
    """Show different plane frames for animation"""
    frame_idx = int(multiplier) % len(plane_frames)
    print(plane_frames[frame_idx])

def play_round():
    print("Welcome to Aviator CLI Game with ASCII Art!")
    print("Press Enter to start the round.")
    input()
    multiplier = 1.0

    while True:
        clear()
        show_plane(multiplier)
        time.sleep(0.3)
        increment = random.uniform(0.2, 0.7)
        multiplier += increment
        crash_chance = random.random()
        print(f"Multiplier: x{multiplier:.2f}  | Press 'c' to cash out or Enter to continue:")
        choice = input().strip().lower()
        if crash_chance < 0.12:
            clear()
            print("CRASH!")
            print("""
             _.-._
          .-.(_).-.
          \\       /
           \\     /
            `-.-'
            CRASH!
            """)
            return 0.0
        if choice == 'c':
            clear()
            print(f"Congratulations! You cashed out at x{multiplier:.2f}")
            show_plane(multiplier)
            return multiplier

def main():
    total_score = 0.0
    while True:
        result = play_round()
        total_score += result
        print(f"Total score: {total_score:.2f}")
        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing Aviator CLI Game!")
            break

if __name__ == "__main__":
    main()
