def marks(**kwargs):
    # kwargs is a directory with all the key value pairs which were passed to marks.
    for item in kwargs.keys():
        print(f"the marks of {item} is {kwargs[item]}")

marks(shubham = 34, vikrant = 54, jack = 34 , Marie = 90)