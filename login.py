d={}
def registration():
    global d
    while True:
        un= input ("enter username")
        if un in d.keys():
            print ("Username already exists")
            continue
        break

    d[un]={}
    d[un]["name"]=input("enter name")
    d[un]["age"]=input("enter age")
    d[un]["psd"]=input("enter password")

registration()
print(d)
