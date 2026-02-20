import numpy as np 
import matplotlib.pyplot as plt

def main():

    # Initial Guesses
    xl1 = 0
    xh1 = 1

    xl2 = 0.25
    xh2 = 0.5

    xl3 = 0
    xh3 = 3

    # Tolerance (10^-8)
    tol = 0.00000001

    # Guess how many iterations it'll take
    I = 50

    # Get roots for different initial guesses
    [root1, Roots1, N1, rel_error1] = bisection(f, xl1, xh1, tol, I)
    [root2, Roots2, N2, rel_error2] = bisection(f, xl2, xh2, tol, I)
    [root3, Roots3, N3, rel_error3] = bisection(f, xl3, xh3, tol, I)

    # Prints results to the screen
    print('The root is: ', root1, "and the number of iterations is: ", N1, "and the relative error is: ", rel_error1)
    print('The root is: ', root2, "and the number of iterations is: ", N2, "and the relative error is: ", rel_error2)
    print('The root is: ', root3, "and the number of iterations is: ", N3, "and the relative error is: ", rel_error3)

    # x values for plotting
    x = np.linspace(.25, .5)

    # Figure 
    fig, ax = plt.subplots()

    # Plotting function
    ax.plot(x, f(x), label = 'f(x)')

    # Plotting roots
    ax.scatter(Roots1[0:N1-1], np.zeros(N1-1), color = 'r', label = 'Initial Guesses: 0, 1')
    ax.scatter(Roots2[0:N2-1], np.zeros(N2-1), color = 'b', label = 'Initial Guesses: 0.25, 0.5')
    ax.scatter(Roots3[0:N3-1], np.zeros(N3-1), color = 'g', label = 'Initial Guesses: 0,3')

    # Figure parameters
    ax.grid(True)
    ax.set_xlim(0.25, .5)
    ax.set_ylim(-0.2, 0.2)
    ax.legend(loc = 'upper left')

    # Show figure
    plt.show()

    # Plot number of iterations as a function of distance from root 
    dist1 = max( abs(xl1-root1), abs(xh1-root1))
    dist2 = max( abs(xl2-root2), abs(xh2-root2))
    dist3 = max( abs(xl3-root3), abs(xh3-root3))

    # Graph data
    distances = [dist2, dist1, dist3]
    iterations = [N2, N1, N3]

    # Plotting
    plt.figure()
    plt.plot(distances, iterations, marker = 'o')
    plt.xlabel('Distance from Root')
    plt.ylabel('Number of Iterations')
    plt.title('Number of Iterations vs Distance from Root')
    plt.grid(True)
    plt.show()

# f is the function we want the zero of 
# xl (low) and xh (high) are our initial guesses
# tol defines acceptable relative error
def bisection(f, xl, xh, tol, I):

    # Begin iteration counter
    i = 1

    # Create array for roots
    Roots = np.zeros(I)

    # begin relative error at a value greater than the tolerance so that the loop will run at least once
    rel_error = tol + 1

    while rel_error > tol:

        # Calculates midpoint
        x_midpoint = (xl+xh)/2

        # Stores the new value
        Roots[i-1] = x_midpoint

         # Checks the sign diff of the function at the midpoint and low point 
        if f(x_midpoint)*f(xl) < 0:

            # New guess
            xh  = x_midpoint

            # Checks how close the new value is to the old value
            rel_error = abs(xh-xl)/xh

            x_root = xh

        else:

            # New guess
            xl = x_midpoint

            # Checks how close the new value is to the old value
            rel_error = abs(xh-xl)/xl

            x_root = xl

        i = i + 1
     
    return [x_root, Roots , i, rel_error]

def f(x):

    y = x*x*x - 7*x*x + 14*x - 5

    return y




if __name__ == '__main__':
    main()