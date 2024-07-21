from math import cos, acos, radians, degrees


def main(N=None, vinkel=None, transmittans=None):
    if N is None:
        N = 1
        while transmittans > cos(radians(vinkel) / N) ** (2 * N):
            N += 1
        print(f"N: {N} st polarisatorer")
    elif transmittans is None:
        print(f"Transmittans: {cos(radians(vinkel) / N) ** (2 * N)}")
    elif vinkel is None:
        print(f"Vinkel: {degrees(N * acos(transmittans ** (1 / (2 * N)))):.0f}")


if __name__ == '__main__':
    main(N=None, vinkel=90, transmittans=0.99)
