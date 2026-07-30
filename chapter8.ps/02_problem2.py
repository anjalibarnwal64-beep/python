def f_to_C(f):
    return 5*(f-32)/9

f = int(input("enter temerature in F:"))
c= f_to_C(f)
print(f"{round(c,2)} degree C ")