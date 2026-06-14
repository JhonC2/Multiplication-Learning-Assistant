from ai import call_gpt
import random

print("Learn the multiplication tables in a fun way.")
num_multiply = int(input("Which multiplication table do you want to learn today? "))
multiply_table = call_gpt(f"Create the multiplication table from 1 to 12 for this number {num_multiply}")
print("Thinking.....")
print(multiply_table)

exercise_number = int(input("Do you want exercises to practice? 1=yes/2=no: "))    
if exercise_number == 1:
    while exercise_number == 1:
        random_num = random.randint(1, 12)
        total_value = int(input(f"The multiplication of {random_num} * {num_multiply} is: "))
        total_multiply = random_num * num_multiply

        if total_multiply == total_value:
            print("Correct!!!")
        else:
            print("Not exactly.")
            print(f"The answer is {total_multiply}")

        exercise_number = int(input("Do you want exercises to practice? 1=yes/2=no: "))
else:
    print("See you soon.")
    print("Keep practicing.")