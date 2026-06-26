def logging_in(function):
    def wrapper(*args):
        print(f"You called {function.__name__}{args}")
        print(f"It returned {function(*args)}")
    return wrapper


@logging_in
def a_function(*args):
    return sum(args)

a_function(1,2,3)