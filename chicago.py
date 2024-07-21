HAND_P = (
        "PAR",
        "TVÅPAR",
        "TRISS",
        "STEGE",
        "FÄRG",
        "KÅK",
        "FYRTAL",
        "FÄRGSTEGE",
        "ROYALFLUSH"
)


def hand_p(hand, spelare, p_till):
    HAND_P = {
        "PAR": 1,
        "TVÅPAR": 2,
        "TRISS": 3,
        "STEGE": 4,
        "FÄRG": 5,
        "KÅK": 6,
        "FYRTAL": fyrtal(spelare, p_till) if hand == "FYRTAL" else 0,
        "FÄRGSTEGE": 11,
        "ROYALFLUSH": 20
    }

    return HAND_P[hand]


def fyrtal(spelare, p_till):
    inp = input("Vill du nu nolla motståndarna? ").upper()
    if inp == "JA":
        for namn in spelare:
            if namn != p_till:
                spelare[namn]["poäng"] = 0
        return 0
    else:
        return 8


def vems(spelare: dict, typ: str) -> str:
    vem = None

    while vem not in spelare.keys():
        if typ == "UTSPEL":
            vem = input("Vinst av utspel: ").upper()
        elif typ == "HAND":
            vem = input("\nVem har högsta hand? ").upper()
        elif typ == "CHICAGO":
            vem = input("Vem? ").upper()

    return vem


def hogsta_hand(spelare, p_till):
    hand = None

    while hand not in HAND_P:
        hand = input("Högsta hand? ").upper()

    return hand_p(hand, spelare, p_till)


def main(spelare):
    spelare = {}

    antal_deltagare = int(input("Antal spelare: "))

    for deltagare in range(antal_deltagare):
        print(f"Spelare {deltagare + 1}:")
        namn = input("Namn: ").upper()
        spelare[namn] = {"poäng": 0, "chicpass": False, "skamrutor": 0}

    vinnare = None

    while not vinnare:
        bytstopparna = []
        for p in spelare:
            if spelare[p]["poäng"] >= 41:
                bytstopparna.append(p)

        print("\nNy runda")
        if bytstopparna:
            print(f"{bytstopparna} har köpstopp!")

        print("\nFörsta bytet")
        vem = vems(spelare, "HAND")
        spelare[vem]["poäng"] += hogsta_hand(spelare, vem)

        chickare = []
        for p in spelare:
            if spelare[p]["poäng"] >= 15:
                chickare.append(p)

        if chickare and input(f"Vill {chickare} köra en chicago?").upper() == "JA":
            p_till = vems(spelare, "CHICAGO")
            inp = input("Lyckad? ").upper()
            if inp == "JA":
                spelare[p_till]["poäng"] += 15
                spelare[p_till]["chicpass"] = True
            else:
                spelare[p_till]["poäng"] -= 15
                spelare[p_till]["skamrutor"] += 1
        else:
            print("\nUtspel")

            p_till = vems(spelare, "UTSPEL")
            spelare[p_till]["poäng"] += 5
            if input("Gick ut på tvåa? ").upper() == "JA":
                spelare[p_till]["poäng"] += 5

            vem = vems(spelare, "HAND")
            spelare[vem]["poäng"] += hogsta_hand(spelare, vem)

        for namn, data in spelare.items():
            print(f"{namn}: {data}")

        for namn, value in spelare.items():
            if value["poäng"] > 52 and value["chicpass"]:
                vinnare = namn

    print(f"\n{vinnare} har vunnit!")
    print(f"\nSpelardata: ")
    for namn, data in spelare.items():
        print(f"{namn}: {data}")


if __name__ == "__main__":
    main(input("Återta spel? "))
