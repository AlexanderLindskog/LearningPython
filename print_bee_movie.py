from time import sleep


def load_bee(file):
    with open(file) as script:
        return [line for line in script]


def print_movie(script):
    for line in script:
        print(line)
        sleep(1)


print_movie(load_bee("bee_movie.txt"))
