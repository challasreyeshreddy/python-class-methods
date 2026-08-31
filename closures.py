def movie (movie_name):
    def person(person_name):
        print(f"{person_name} person booked ticket for the {movie_name} movie")
    return person

x=movie("spider man")
x(2)

def multiply (a):
    def number(b):
        return a*b
    return number
x=multiply(2)
print(x(3))