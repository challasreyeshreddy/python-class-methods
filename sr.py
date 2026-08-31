def square(x) :
    return x * x

print(square(5))

square = lambda x: x * x
print(square(5))

add = lambda x, y: x + y
print(add(1, 2))

full_name = lambda first, last: f'{first} {last}'
print(full_name(first='John', last='Smith'))

numbers = [2, 4, 0, 8, 5, 4, 8]
numbers.sort(key=lambda x: x)
print(numbers)

students = [('Alice', 80), ('Bob', 75), ('Charlie', 70)]
students.sort(key=lambda x: x[1])
print(students)