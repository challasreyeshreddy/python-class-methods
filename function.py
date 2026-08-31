section 1 : Functions

def say_hello():
    print("Welcome to Python!")
say_hello()

def add(a,b):
    return a+b
result=add(2,2)
print(result)

def no_return_function():
    print("This function has no return statement.")
result = no_return_function()
print("The result is:", result)

def area_of_rectangle(length, width):
    return length * width
result = area_of_rectangle(6, 4)
print("The area of the rectangle is:", result)

We use functions because they make our code simple and neat. Instead of writing the same steps again and again, we put them inside a function and just call it when needed

section 2: Single & Multiple Parameters

def greet(name):
    print("hello,"+name+"!")
greet("bob")
greet("alice")

def student_info(name,age,grade):
    print(f"NAME:{name},Age:{age},grade:{grade}")
student_info("bob",20,"A")

def mul(a,b,c):
    return a*b*c
result=mul(1,2,3)
print(result)

def describe_pet(animal,name):
    print(f"My {animal} is named {name}")
describe_pet("dog","scooby")

Q3.  What happens if you call a function with fewer arguments than parameters? Try it and note the error
def add(a,b):
    return a+b
res=add(1)
print(res)

def power(base,exponent):
    return base**exponent
result=(2**3)
print(result)

def full_name(first,middle,last):
    return first + " " + middle +" " + last
result=full_name("patrick" ,"james", "cummins")
print(result)

section 3 Postional Arguments

def intro(name,city,hobby):
    print(f"{name},{city},{hobby}")
intro("jack","new york","running")

def sub(a,b):
    return a-b
print(sub(10,3))
print(sub(3,10))

When we say positional arguments, we mean that the meaning of each argument depends on the position it’s placed in when calling a function.

def bio(first_name,last_name,age):
    print(f"{first_name}{last_name}{age}")
bio("bob","jack","20")

def names(name1,name2,name3):
    print(f"{name1}{name2},{name3}")
names("henry","philips","williamson","mitchell")

section:4 keyword Arguments

def send_email(to,subject,body):
    print(f"to:{to} subject:{subject} body:{body}")
send_email(to="rita",subject="meet up",body="on 29th")

def create_profile(username,email,age):
    print(f"username:{username} email:{email} age:{age}")
create_profile(username="sr",email="22@gmail.com",age="22")

def abc(a,b,c):
    print(a,b,c)
abc(a=1,2,c=3)

def book_ticket(name,start,destination,seats):
    print(f"{name} {start} {destination} {seats}")
book_ticket("name=alice","start=delhi","destination=mumbai","seats=2")

With positional arguments, you have to remember the order of parameters, but with keyword arguments, the names act like labels.


section : 5 default parameters

def create_account(username, role='student', active=True):
    print(f"User: {username}, Role: {role}, Active: {active}")
create_account("alice123")

def power(base, exponent=2):
    return base ** exponent
print(power(5))
print(power(5,3))

def connect(host,port=3306,protocol='TCP'):
    print(f"connecting to {host} on port{port} using protocol {protocol}")
connect("123")

def func(age,name='guest'):
    print(f"name:{name},age:{age}")
func(20)

def discount_price(price,discount=10):
    return price - (price*discount/100)
print(discount_price(100))
print(discount_price(200,20))

Using a default parameter makes your function more flexible than hardcoding a value inside it.

If you hardcode a value, the function always uses that value, and you can’t change it without editing the function itself.

With a default parameter, you get a sensible default and the freedom to override it when needed.

section:6 *ARGS and *kargs

def mul_all(*args):
    product=1
    for num in args:
        product*=num
    return product
print(mul_all(1,2,3,6))

def display_tags(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")
display_tags(name="sr",age=22)

def describe_person(name,*hobbies):
    print(f"name:{name}")
    if hobbies:
        print("hobbies:")
        for hobby in hobbies:
            print(f"-{hobby}")
        else:
            print("no hobbies listed.")
describe_person("alice","running","playing")
describe_person("bob")

def f(*args):
    print(type(args))
f(1,2,3)  <class 'tuple'>

def create_html_tag(tag,**attributes):
    attrs= " ".join(f"{key}='{value}'" for key ,value in attributes.items ())
    print(f"<{tag} {attrs}>")
create_html_tag('a',href='https://python.org',target='_blank')

def mixed(a,b,*args,**kargs):
    print("a:",a)
    print("b:",b)
    print("args:",args)
    print("kargs:",kargs)
mixed(10,20,30,40,50,name="alice",age=25)

section :7 functional refrences

count=len
my_list=[1,2,3,4,5]
print(count(my_list))

def run_twice(func, value):
    return func(func(value))
print(run_twice(str.upper, "hello"))
print(run_twice(lambda x: x*2, 3))

funcs = {
    "upper": str.upper,
    "lower": str.lower,
    "title": str.title
}
choice = "title"
text = "python programming"
print(funcs[choice](text))

def make_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier
times3=make_multiplier(3)
print(times3(10))

func_dict = {
    "up": str.upper,
    "capital": str.upper
}
text = "hello"
print(func_dict["up"](text))
print(func_dict["capital"](text))

section:8 lambda

cube = lambda n: n**3
print(cube(4))  # Output: 64

larger = lambda x, y: x if x > y else y
print(larger(10, 25))  # Output: 25

even = lambda n: n % 2 == 0
print(even(6))  # Output: True

items = [(1,'banana'), (2,'apple'), (3,'cherry')]
items.sort(key=lambda x: x[1])
print(items)  # Output: [(2, 'apple'), (1, 'banana'), (3, 'cherry')]

def square(n):
    return n**2

call_square = lambda x: square(x)
print(call_square(5))  # Output: 25

section : 9 map,filter,reduce,sorted

celsius = [0, 20, 37, 100]
fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))
print(fahrenheit)  # [32.0, 68.0, 98.6, 212.0]

words = ["apple", "Banana", "cherry", "Dog", "elephant"]
capital_words = list(filter(lambda w: w[0].isupper(), words))
print(capital_words)  # ['Banana', 'Dog']

from functools import reduce

numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print(product)  # 120

people = [("Alice", 25), ("Bob", 30), ("Charlie", 20)]
sorted_people = sorted(people, key=lambda p: p[1], reverse=True)
print(sorted_people)


nums = list(range(1, 11))
evens_squared = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, nums)))
print(evens_squared)

def my_map(func, lst):
    result = []
    for item in lst:
        result.append(func(item))
    return result

# Verify
nums = [1, 2, 3, 4]
print(my_map(lambda x: x*2, nums))       # [2, 4, 6, 8]
print(list(map(lambda x: x*2, nums)))    # [2, 4, 6, 8]

strings = ['cat', 'elephant', 'dog', 'rhinoceros']
longest = reduce(lambda x, y: x if len(x) > len(y) else y, strings)
print(longest)  # 'rhinoceros'

