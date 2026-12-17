import random
import time

def make_question():
    #return a random binary question and its answer
    number = random.randint(1,31)
    prompt = f"What is {number} in binary? "
    answer = format(number, "b")
    return prompt, answer

def calculate_points(seconds):
    #faster answers score more with 10 points minimum
    return max(10, 100 - int(seconds * 5))

def ask_question():
    #ask a question and return the points earned
    prompt, answer = make_question()
    start = time.time()
    reply = input(prompt).strip()
    seconds = time.time() - start

    if reply == answer:
        #shows the points earned if the player is correct
        points = calculate_points(seconds)
        print(f"Correct! {seconds:.1f}s, +{points} points")
        return points

    else:
        #tells the player the correct answer
        print(f"Wrong, it was {answer}")
        return 0
