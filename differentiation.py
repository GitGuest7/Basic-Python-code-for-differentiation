import numpy as np
import matplotlib.pyplot as plt
#in case if you cannot access these numbers (don't have math module, etc):
e = 2.7182818284590452353602874713526624977572470936999595749669676277240766303535475945713821785251664274 #euler's number, rounded to 100 digits
pi = 3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679 #pi, rounded to 100 digits
start = 0
end = 5
accuracy = 1000

x = np.linspace(start, end, accuracy)
y = np.sin(e**(-x))   #edit this to differentiate other equations
dy_dx = np.gradient(y, x)
d2y_dx2 = np.gradient(dy_dx, x)

plt.plot(x,y, label='original', color='blue')
plt.plot(x,dy_dx, label='detrivative', color='red')
plt.plot(x,d2y_dx2, label='2nd detrivative', color='green')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.show()
