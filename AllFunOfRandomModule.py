import random

print(random.random())

print(random.randint(1, 10))

print(random.randrange(1, 10, 2))

fruits = ["Apple", "Mango", "Banan", "Orange"]
print(random.choice(fruits))

numbers1 = [10, 20, 30, 40, 50]
print(random.choices(numbers1, k=20))

numbers2 = [100, 200, 300, 400, 500]
print(random.sample(numbers2, k=3))

numbers3 = [1000, 2000, 3000, 4000, 5000]
print(random.shuffle(numbers3))
print(numbers3)