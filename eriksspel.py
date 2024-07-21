def skrivutspelplan(spelplan):
    print(spelplan[0:3])
    print(spelplan[3:6])
    print(spelplan[6:9])


def kollar3irad(spelplan):
    if spelplan[0] == spelplan[1] == spelplan[2]:
        return True
    if spelplan[3] == spelplan[4] == spelplan[5]:
        return True
    if spelplan[6] == spelplan[7] == spelplan[8]:
        return True
    if spelplan[0] == spelplan[3] == spelplan[6]:
        return True
    if spelplan[1] == spelplan[4] == spelplan[7]:
        return True
    if spelplan[2] == spelplan[5] == spelplan[8]:
        return True
    if spelplan[0] == spelplan[4] == spelplan[8]:
        return True
    if spelplan[6] == spelplan[4] == spelplan[2]:
        return True


def vinnaren(spelplan):
    if spelplan[0] == spelplan[1] == spelplan[2]:
        return spelplan[0]
    if spelplan[3] == spelplan[4] == spelplan[5]:
        return spelplan[3]
    if spelplan[6] == spelplan[7] == spelplan[8]:
        return spelplan[6]
    if spelplan[0] == spelplan[3] == spelplan[6]:
        return spelplan[0]
    if spelplan[1] == spelplan[4] == spelplan[7]:
        return spelplan[1]
    if spelplan[2] == spelplan[5] == spelplan[8]:
        return spelplan[2]
    if spelplan[0] == spelplan[4] == spelplan[8]:
        return spelplan[0]
    if spelplan[6] == spelplan[4] == spelplan[2]:
        return spelplan[6]


spelplan = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
spelareO = input("O ").upper()
spelareX = input("X ").upper()


while not kollar3irad(spelplan):
    skrivutspelplan(spelplan)
    spelareO_placering = input(spelareO + " vart vill du sätta din cirkel? ")
    spelareO_placering = int(spelareO_placering)
    spelplan[spelareO_placering - 1] = "O"
    skrivutspelplan(spelplan)
    if kollar3irad(spelplan):
        break
    spelareX_placering = input(spelareX + " vart vill du sätta ditt kryss? ")
    spelareX_placering = int(spelareX_placering)
    spelplan[spelareX_placering - 1] = "X"

vemvann = vinnaren(spelplan)
if "O" == vemvann:
    print(spelareO + " VANN!")
if "X" == vemvann:
    print(spelareX + " VANN!")

