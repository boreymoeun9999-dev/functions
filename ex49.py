def sum(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def main(a,b):
    return sum(a,b)+mul(a,b)-mul(a,b)-sub(a,b)

print(sum(4,6))
