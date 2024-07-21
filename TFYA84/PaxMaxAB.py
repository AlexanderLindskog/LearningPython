import numpy as np


def main():
    print('(cm)')
    f1 = float(input('f1 = '))
    f2 = float(input('f2 = '))
    L = float(input('L = '))
    a = float(input('a = '))

    Asys = 1 - L / f1
    Bsys = L
    Csys = L / (f1 * f2) - 1 / f1 - 1 / f2
    Dsys = 1 - L / f2
    Tsys = np.matrix([[Asys, Bsys],
                      [Csys, Dsys]])

    feff = -(Csys ** -1)
    b = (-a * (1 - L/f1) - L)/(1 - a / feff - L / f2)

    Ta = np.matrix([[1, a],
                    [0, 1]])
    Tb = np.matrix([[1, b],
                    [0, 1]])
    Tx = Tb * Tsys * Ta

    print(f'Asys = {Asys}')
    print(f'Bsys = {Bsys}')
    print(f'Csys = {Csys}')
    print(f'Dsys = {Dsys}')
    print(f'Tsys = \n{np.round(Tsys, 2)}')
    print(f'feff = {feff}')
    print(f'b = {b}')
    print(f'Tx = \n{np.round(Tx, 2)}')


if __name__ == '__main__':
    main()
