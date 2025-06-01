import random

# Random float between 0 and 1
print(random.random())

# Random integer between 1 and 100
print(random.randint(1, 100))

# Random float between 1.5 and 6.5
print(random.uniform(1.5, 6.5))

# Random item from list
fruits = ['apple', 'banana', 'cherry']
print(random.choice(fruits))

# Random sample from list
print(random.sample(fruits, 2))

# Shuffle a list
random.shuffle(fruits)
print(fruits)
