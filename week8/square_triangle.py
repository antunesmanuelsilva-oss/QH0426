import matplotlib.pyplot as plt

def square():
    x = [1,1,4,4,1]
    y = [1,4,4,1,1]
    plt.plot(x,y,'b-s')

def triangle():
    x = [2,2.5,3,2]
    y = [2,3.5,2,2]
    plt.plot(x,y,'o-')

square()
triangle()
plt.show()

