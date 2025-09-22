def login(func):
    def wrapper(name, isauthenticated):
        if isauthenticated:
            return func(name)
        else:
            print("Access denied.")
            return False
    return wrapper

@login
def viewProfile(name):
    print("Hello", name)

viewProfile("Hari", True)  
viewProfile("priya", False)   