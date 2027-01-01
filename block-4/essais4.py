def double_affiche(x):
    print(x *2)
    return x * 2
def double(x):
    return x * 2

a = double_affiche(4)
b = double(4)
print("a =", a)
print("b =", b, "and b + 1 =", b + 1)



def double(x):
    return x * 2 

assert double(0) == 1
assert double(4) == 8
assert double(-1) == -2
print("everything is fine")


def motion_garde(x):
    assert x >=15
    return("accepted")
a=motion_garde(15)
print(a)
    
 

