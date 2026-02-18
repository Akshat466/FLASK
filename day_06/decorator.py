def sistec(func):
    def wrapper(name):
        print("welcome to sistec")
        result = func(name)
        print("you are in sistec")
        return result
    return wrapper
@sistec
def hello(name):
    return f"{name}"


print(hello("akshat"))