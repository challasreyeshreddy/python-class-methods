def electricity(rate_per_unit):
    def bill(units):
        total=rate_per_unit*units
        return total
    return bill
n=electricity(100)
print(n(10))
print(n)

def salary(bonus):
    def hike(x):
        total=x+bonus
        return total
    return hike
n=salary(100000)
print(n(1000))


