def welcome():
  print('Go')
  return 'hello'

welcome()

def what_prints():
    print('Hello World!')
    return 'Exiting this function.'
    print('This course is awesome!')

what_prints()

def search(f):
    x = 0
    while True:
        if f(x):
            return x
        x += 1

def inverse(f):
    return lambda y: search(lambda x: f(x) == y)