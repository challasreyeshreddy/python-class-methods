ans=[1,1]
def quiz():
    l=[]
    print("what is ntg?")
    print("1:Nothing,2:n,3:nnn,4:nt")
    a=int(input())
    l.append(a)
    print("what is a capital of india?")
    print("1:Delhi,2:goa,3:rajasthan,4:Andhra")
    a=int(input())
    l.append(a)
    return l
a=quiz()
for i in range (2):
    if a[i]==ans[i]:
        print("you are correct")
    else:
        print("you are wrong ")