import numpy as np
import matplotlib.pyplot as plt

theta = np.linspace(0.01, 2*np.pi, 360)

def dipole(theta):
    return np.cos(np.pi/2 * np.cos(theta)) / np.sin(theta)

def loop(theta):
    return np.sin(theta)

def array(theta, n, steer):
    total = 0
    for i in range (n):
        total = total + np.exp(1j * i * np.pi * (np.cos(theta) - np.cos(np.radians(steer))))
    return total /n
def plot_pattern(pattern, title):

    ax = plt.subplot(projection = "polar")
    ax.plot(theta, np.abs(pattern))
    ax.set_title(title)
    plt.savefig(title + ".png")
    plt.show()

def plot_3d(func, title):
    t = np.linspace(0.01, np.pi, 100)
    p = np.linspace(0, 2*np.pi, 100)
    T, P = np.meshgrid(t, p)
    R = np.abs(func(T))
    X = R*np.cos(T)
    Y = R*np.sin(T) * np.cos(P)
    Z = R*np.sin(T) * np.sin(P)
    ax = plt.subplot(projection = "3d")
    ax.plot_surface(X, Y, Z)
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.set_zlim(-1, 1)
    ax.set_title(title)
    plt.show()
choice = input("Which antenna would you like to simulate? ")
if choice == "dipole":
    plot_pattern(dipole(theta), "Halfwave dipole")
    plot_3d(dipole, "Dipole 3D")
elif choice == "loop":
    plot_pattern(loop(theta), "Loop antenna")
    plot_3d(loop, "Loop 3D")
elif choice == "array":
    n = int(input("How many antennas "))
    steer = int(input("what angle would you like the beam to be directed "))
    plot_pattern(array(theta, n, steer), "An Array of antennas")
    plot_3d(lambda t: array(t, n, steer), "Array 3D")
else:
    print("Unknown Antenna, try Dipole, Loop or Array")
