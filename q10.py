lst = [10, 20, 30]
tpl = (10, 20, 30)
st = {10, 30}
dct = {'a': 10, 'b': 20}

val = 20


if val in lst and val in tpl:
    
    
    if 'b' in dct and val not in st:
        print("Path A")  
    else:
        print("Path B")   

else:
    print("Path C")       