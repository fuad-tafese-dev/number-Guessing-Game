import random
print("Welcome to the number Guessing Game")
print("I'm thinking a number between 1 & 100")
def play_game():
    random_no = random.randint(1, 100)
    print(random_no)
    difficulty_level_of_game = input("Choose a difficulty. Type easy or hard: ")
    if difficulty_level_of_game == 'easy':
        difficulty_level = 10
    else:
        difficulty_level = 5

    continue_guessing = True
    while continue_guessing:
        print(f'you have {difficulty_level} attempt to guess the number')
        if difficulty_level == 0:
            continue_guessing = False
            print('you went over')
        else:
            guess = int(input("Make a guess: "))
            if guess == random_no:
                continue_guessing = False
                print(f'you got it the number was {random_no}')
            elif guess > random_no:
                print('too high')
            elif guess < random_no:
                print('too low')

        difficulty_level -= 1


play_game()

