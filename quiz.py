from questions import ask_question

ROUNDS = 5

def play_quiz():
    #ask several questions and show the total score
    total = 0
    for number in range(1, ROUNDS + 1):
        print(f"\nQuestion {number} of {ROUNDS}")
        total += ask_question()
    print(f"\nFinal score: {total}")

def main():
    #show the menu until the player quits
    while True:
        choice = input("\n1. Play\n2. Quit\nChoose: ").strip()
        if choice == "1":
            play_quiz()
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Please enter 1 or 2.")

if __name__ == "__main__":
    main()