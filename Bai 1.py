# a) Convert two lists into a dictionary
keys = ['name', 'age', 'city']
values = ['Alice', 25, 'Hanoi']
dict_a = dict(zip(keys, values))
print(dict_a)

# b) Merge two Python dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = dict1 | dict2   # works in Python 3.9+
print(merged)

# d) Initialize dictionary with default values
employees = ["Alice", "Bob", "Charlie"]
defaults = {"designation": 'Developer', "salary": 50000}
dict_d = dict.fromkeys(employees, defaults)
print(dict_d)

# e) Create a dictionary by extracting keys from another dictionary
sample_dict = {"name": "Kelly", "age": 25, "salary": 8000, "city": "New York"}
keys = ["name", "salary"]
new_dict = {k: sample_dict[k] for k in keys}
print(new_dict)

# f) Delete a list of keys from a dictionary
sample_dict = {"name": "Kelly", "age": 25, "salary": 8000, "city": "New York"}
keys_to_remove = ["name", "salary"]
for k in keys_to_remove:
    sample_dict.pop(k, None)
print(sample_dict)

# g) Check if a value exists in dictionary
sample_dict = {"a": 1, "b": 2, "c": 3}
print(2 in sample_dict.values())

# h) Rename key of a dictionary
sample_dict = {"name": "Kelly", "age": 25, "salary": 8000, "city": "New York"}
sample_dict["location"] = sample_dict.pop("city")
print(sample_dict)

# i) Get key of a minimum value
sample_dict = {"Physics": 82, "Math": 65, "History": 75}
min_key = min(sample_dict, key=sample_dict.get)
print(min_key)

# j) Change value of a key in nested dictionary
sample_dict = {
    "emp1": {"name": "Jhon", "salary": 7500},
    "emp2": {"name": "Emma", "salary": 8000},
    "emp3": {"name": "Brad", "salary": 6500}
}
sample_dict["emp3"]["salary"] = 8500
print(sample_dict)

#2).Write a Python program that counts the number of times characters appear in a text paragraph
text = "hello world"
freq = {}
for char in text:
    freq[char] = freq.get(char, 0) + 1
print("Character frequency:", freq)
#3).Write a program using a dictionary containing keys starting from 1 and values containing prime numbers less than a value N
N = int(input("Enter a value for N: "))
prime_dict = {}
key = 1
for i in range(2, N):
    is_prime = True
    for j in range(2, int(i**0.5) + 1):
        if i % j == 0:
            is_prime = False
            break
    if is_prime:
        prime_dict[key] = i
        key += 1
print("Dictionary of primes less than", N, ":", prime_dict)


