import numpy as np
from scipy.differentiate import derivative
from scipy.special import jv
import matplotlib.pyplot as plt

def main():

    # Initial Guesses
    x01 = 0
    x02 = 1
    x03 = 3

    # Tolerance (10^-8)
    tol = 0.00000001

    # Guess how many iterations it'll take 
    I = 80

    # Get roots for different initial guesses
    [root1, Roots1, N1, rel_error1] = newton_raphson(f, x01, tol, I)
    [root2, Roots2, N2, rel_error2] = newton_raphson(f, x02, tol, I)
    [root3, Roots3, N3, rel_error3] = newton_raphson(f, x03, tol, I)

    # Prints results to the screen
    print('The root is: ', root1, "and the number of iterations is: ", N1)
    print('The root is: ', root2, "and the number of iterations is: ", N2)
    print('The root is: ', root3, "and the number of iterations is: ", N3)
    
    # x values for f
    x = np.linspace(-3, 6)


    # Create figure
    fig, ax = plt.subplots()

    # Plot f
    ax.plot(x, f(x), label = 'f(x)')

    # Plotting output of roots
    ax.scatter(Roots1[0:N1-1], np.zeros(N1-1), color = 'r', label = 'Initial Guess: 0')
    ax.scatter(Roots2[0:N2-1], np.zeros(N2-1), color = 'b', label = 'Initial Guess: 1')
    ax.scatter(Roots3[0:N3-1], np.zeros(N3-1), color = 'g', label = 'Initial Guess: 3')

    # Figure parameters
    ax.grid(True)
    ax.set_xlim(-3, 6)
    ax.set_ylim(-0.2, 1.5)
    ax.legend(loc = 'upper left')
    plt.show()

    # Plot number of iterations as a function of distance from root 
    dist1 = abs(x01-root1)
    dist2 = abs(x02-root2)
    dist3 = abs(x03-root3)

    # Graph data
    distances = [dist1, dist2, dist3]
    iterations = [N1, N2, N3]

    # Plotting
    plt.figure()
    plt.plot(distances, iterations, marker = 'o')
    plt.xlabel('Distance from Root')
    plt.ylabel('Number of Iterations')
    plt.title('Number of Iterations vs Distance from Root')
    plt.grid(True)
    plt.show()

    # Bessel Functions
    Bessel_x = np.linspace(0, 20, 500)
    Bessel_y = jv(1, Bessel_x)

    # Plot Bessel Functions
    plt.figure()
    plt.plot(Bessel_x, Bessel_y)
    plt.xlabel('x')
    plt.ylabel('J1(x)')
    plt.title('Bessel Function of the First Kind of Order 1')
    plt.grid(True)
    plt.show()

    # Newton Raphson on Bessel Function
    Guesses = [3.7, 7.02, 10.2, 13.3, 16.48, 19.6]
    I = 100
    tol = 1e-12
    for guess in Guesses:
        [root, Roots, N, rel_error] = newton_raphson(lambda x: jv(1,x), guess, tol, I)
        print('The root is: ', root, "and the number of iterations is: ", N, "and the relative error is: ", rel_error)

def newton_raphson(f, x0, tol, I):

    # Begin iteration counter
    i = 1

    # Array for storeing roots 
    Roots = np.zeros(I)

    Roots[0] = x0

    # begin relative error at a value greater than the tolerance so that the loop will run at least once
    rel_error = tol + 1

    while rel_error > tol:

        # Calulates Derivative
        df = derivative(f, x0)

        # Gets approximation
        df_x0 = df.df


        x_new = x0 - f(x0)/df_x0

        # Checks how close the new value is to the old value
        rel_error = abs(abs(x_new-x0)/x_new)

        # Update guess for next iteration
        x0 = x_new

        # Stores the current value 
        Roots[i] = x0

        i = i + 1
    
    return [x_new, Roots,i, rel_error]

# Function we want the zero of
def f(x):

    y = x*x*x - 7*x*x + 14*x - 5

    return y

if __name__ == "__main__":
    main()
