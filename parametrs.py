def total(*a):
    print(sum(a))
total(1,2,3,4,56,89,90,90,45,78,89,87)


def total(*a):
    print(f"total_values")
    sum=0
    for i in a:
        sum=sum+i
    print(sum)

total(1,2,3,4,56,89,90,90,45,78,89,87)


