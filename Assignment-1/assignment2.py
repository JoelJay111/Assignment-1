foods = []

for i in range(5):
    food = input("Enter your favorite food: ")
    foods.append(food)

  
with open("foods.txt", "w") as file:
    for food in foods:
        file.write(food + "\n")

with open("foods.txt", "r") as file:
    foods = file.readlines()


for number, food in enumerate(foods, start=1):
    print(f"{number}. {food.strip()}")