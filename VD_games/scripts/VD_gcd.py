import random
import prompt

def main():
    print("Welcome to the Brain Games!")
    name = prompt.string('May I have your name? ')
    print(f'Hello, {name}!')
    print('Find the greatest common divisor of given numbers.')

    for i in range(3):

        a = random.randint(1, 50)
        b = random.randint(1, 50)

        x, y = a, b
        while y:
            x, y = y, x % y
        correct = x

        print(f'Question: {a} {b}')
        answer = prompt.string('Your answer: ')

        if int(answer) == correct:
            print('Correct!')
        else:
            print(f"'{answer}' is wrong answer ;(. Correct answer was '{correct}'.")
            print(f"Let's try again, {name}!")
            return

    print(f'Congratulations, {name}!')

if __name__ == "__main__":
    main()
