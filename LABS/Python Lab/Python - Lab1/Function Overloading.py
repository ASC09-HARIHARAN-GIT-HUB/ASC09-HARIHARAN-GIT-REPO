def add(*args):
    if all(isinstance(arg, (int, float)) for arg in args):
        return sum(args)
    elif any(isinstance(arg, str) for arg in args):
        return ' '.join(str(arg) for arg in args)
    else:
        return "Invalid input"

print(add(10, 20))
print(add(10, 20, 30))
print(add(10.5, 20.1))
print(add("Hello", 20))
