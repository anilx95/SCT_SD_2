
import random

def get_int(prompt):
    while True:
        val = input(prompt).strip()
        try:
            return int(val)
        except ValueError:
            print("Please enter a valid integer.")

def play_game(min_val=1, max_val=100, max_attempts=7):
    secret = random.randint(min_val, max_val)
    print(f"Guess the number between {min_val} and {max_val}. You have {max_attempts} attempts.")
    attempts = 0
    while attempts < max_attempts:
        attempts += 1
        guess = get_int(f"Attempt {attempts}/{max_attempts}: ")
        if guess == secret:
            print(f'Correct! You win in {attempts} attempts.')
            return
        print('Too low!' if guess < secret else 'Too high!')
    print(f'Sorry, the number was {secret}.')

if __name__ == '__main__':
    while True:
        try:
            min_v = int(input('Min (default 1): ') or 1)
            max_v = int(input('Max (default 100): ') or 100)
            max_a = int(input('Max attempts (default 7): ') or 7)
        except ValueError:
            print('Invalid input, using defaults.')
            min_v, max_v, max_a = 1,100,7
        play_game(min_v, max_v, max_a)
        if input('Play again? (y/n): ').strip().lower() not in ('y','yes'):
            break
