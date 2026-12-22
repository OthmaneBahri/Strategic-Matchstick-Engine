"""Strategic Matchstick Engine (Nim / Marienbad) with Optimal Sprague-Grundy AI.

Visualizes the classic subtraction game using Python's Turtle graphics while
computing optimal moves in real time via memoized Grundy numbers (MEX + XOR).
"""

from functools import lru_cache
from random import randint
from turtle import (
    Turtle,
    backward,
    begin_fill,
    bye,
    circle,
    clearscreen,
    color,
    down,
    end_fill,
    fillcolor,
    forward,
    goto,
    hideturtle,
    left,
    numinput,
    right,
    setheading,
    setup,
    setworldcoordinates,
    textinput,
    title,
    tracer,
    up,
    update,
    width,
)


def config_ecran():
    setup(width=0.9, height=0.9)
    setworldcoordinates(-1100, -1100, 1100, 1100)
    tracer(0)
    hideturtle()
    title("Strategic Matchstick Engine — Nim AI")


# --- GAME THEORY (SPRAGUE-GRUNDY SOLVER) ---


def sumNimXOR(nim1, nim2):
    return nim1 ^ nim2


def mex(values):
    """Minimum Excludant: smallest non-negative integer absent from `values`."""
    seen = set(values)
    n = 0
    while n in seen:
        n += 1
    return n


@lru_cache(maxsize=None)
def _grundy_pile(n, allowed_moves):
    """Memoized Sprague-Grundy number for a single pile of `n` matchsticks."""
    if n <= 0:
        return 0
    reachable = [_grundy_pile(n - move, allowed_moves) for move in allowed_moves if move <= n]
    return mex(reachable)


def valPileAllumettes(n, r):
    return _grundy_pile(n, tuple(r))


def valJeuAllumettes(piles, r):
    if not piles:
        return 0
    allowed = tuple(r)
    nim_sum = 0
    for pile_size in piles:
        nim_sum = sumNimXOR(nim_sum, _grundy_pile(pile_size, allowed))
    return nim_sum


def afficheJoueurStratGagnanteAllumettes(piles, r):
    """Return 1 if the first player has a winning strategy, else 2."""
    return 2 if valJeuAllumettes(piles, r) == 0 else 1


def valJeuAllumettesPremiersCoups(remaining, r):
    """Return an optimal winning move if one exists, otherwise the smallest legal move."""
    allowed = tuple(r)
    for move in allowed:
        if remaining - move >= 0 and _grundy_pile(remaining - move, allowed) == 0:
            return move
    for move in allowed:
        if move <= remaining:
            return move
    return allowed[0]


# --- SCENE RENDERING (TURTLE) ---


def etoiles(nbe):
    color("gold")
    for _ in range(nbe):
        x = randint(-1000, 1000)
        y = randint(-270, 900)
        size = randint(2, 5)
        up()
        goto(x, y)
        down()
        from turtle import dot

        dot(size)


def Lune(taille_croissant):
    up()
    goto(-720, 320)
    down()
    fillcolor("yellow")
    begin_fill()
    circle(70)
    end_fill()
    fillcolor("midnightblue")
    begin_fill()
    color("midnightblue")
    forward(taille_croissant)
    circle(70)
    end_fill()


def cercleRempli(rayon, couleur):
    color("silver")
    fillcolor(couleur)
    begin_fill()
    circle(rayon)
    end_fill()


def nuage(rayon, couleur):
    color("silver")
    x = randint(-900, 900)
    y = randint(400, 800)
    up()
    goto(x, y)
    down()
    cercleRempli(rayon, couleur)
    forward(rayon)
    for _ in range(4):
        cercleRempli(rayon, couleur)
        right(90)


def ciel():
    color("midnightblue")
    begin_fill()
    fillcolor("midnightblue")
    goto(-1100, -1100)
    goto(1100, -1100)
    goto(1100, 1100)
    goto(-1100, 1100)
    goto(-1100, -1100)
    end_fill()

    etoiles(randint(100, 200))
    for _ in range(randint(8, 12)):
        nuage(50, "silver")
    Lune(25)


def arbreMort(taille):
    color("black")
    width(5)
    if taille < 10:
        return
    forward(taille)
    left(30)
    arbreMort(taille * 0.6)
    right(60)
    arbreMort(taille * 0.6)
    left(30)
    backward(taille)
    width(2)


def sol():
    begin_fill()
    fillcolor("saddlebrown")
    up()
    goto(-1100, -310)
    down()
    color("saddlebrown")
    goto(1100, -310)
    goto(1100, -1100)
    goto(-1100, -1100)
    goto(-1100, -310)
    end_fill()


def herbe():
    up()
    goto(-1100, -260)
    down()
    color("forestgreen")
    fillcolor("forestgreen")
    begin_fill()
    goto(-1100, -310)
    goto(1100, -310)
    goto(1100, -260)
    goto(-1100, -260)
    end_fill()

    up()
    goto(-550, -310)
    down()
    setheading(90)
    arbreMort(100)

    up()
    goto(570, -310)
    down()
    setheading(90)
    arbreMort(100)


def thunder(l, x, y, t):
    t.up()
    t.goto(x, y)
    t.down()
    t.speed(0)
    t.color("darkorange")
    t.begin_fill()
    t.fillcolor("darkorange")
    t.goto(x - l, y)
    t.goto(x, y + 4 * l)
    t.goto(x, y - 3 * l)
    t.goto(x + l, y + l)
    t.goto(x, y + l)
    t.end_fill()


def nb_thunder(nb, tb):
    l = 540 / (nb * 2)
    x = -400
    y = 100
    for _ in range(nb):
        thunder(l, x, y, tb)
        x += l * 3.3


def disparition(nbd, x, y, t, l):
    t.speed(0)
    t.color("midnightblue")
    for _ in range(nbd):
        t.begin_fill()
        t.fillcolor("midnightblue")
        t.up()
        t.goto(x - l, 4 * l + y)
        t.down()
        t.goto(x + l, 4 * l + y)
        t.goto(x + l, -3 * l + y)
        t.goto(x - l, -3 * l + y)
        t.goto(x - l, 4 * l + y)
        t.end_fill()
        x += l * 3.3


def reaparition(nbd, x, y, t, l):
    t.speed(6)
    y = y - (410 / 2) + 3 * l
    for _ in range(nbd):
        thunder(l, x, y, t)
        x += l * 3.3


def final(nbd, x, y, t, l):
    t.speed(6)
    y = y - 410 + 3 * l
    for _ in range(nbd):
        thunder(l, x, y, t)
        t.begin_fill()
        t.fillcolor("orange")
        t.up()
        t.goto(x, y - 3 * l)
        t.down()
        t.goto(x - 3, y - 3 * l)
        t.goto(x - 3 * l, y + 2 * l)
        t.goto(x, y - 3 * l)
        t.goto(x + 3, y - 3 * l)
        t.goto(x + 3 * l, y + 2 * l)
        t.goto(x, y - 3 * l)
        t.end_fill()
        x += l * 3.3


def compteur(nbre_allum, t):
    t.clear()
    t.color("white")
    t.up()
    t.goto(-800, -500)
    t.down()
    t.write("Allumettes restantes : " + str(nbre_allum), font=("Arial", 20, "normal"))


def QuiGagne(t, winner):
    t.up()
    t.goto(0, 0)
    t.down()
    if winner == 1:
        t.color("green")
        t.write("Le joueur a gagné, bravo !", align="center", font=("Verdana", 25, "bold"))
    else:
        t.color("red")
        t.write("L'ordinateur a gagné, dommage !", align="center", font=("Verdana", 25, "bold"))
    t.goto(0, -10)
    t.color("midnightblue")
    t.hideturtle()


# --- GAMEPLAY LOOP ---


def joueur(nbre_allum, r):
    msg = f"Combien d'allumettes tirer ? Coups autorisés : {r}"
    tirage = numinput("Tour du joueur", msg)
    if tirage is None:
        return nbre_allum, 0
    tirage = int(tirage)

    while nbre_allum - tirage < 0 or tirage not in r:
        tirage = numinput("Tour du joueur", "Coup invalide. " + msg)
        if tirage is None:
            return nbre_allum, 0
        tirage = int(tirage)

    nbre_allum -= tirage
    print("Il reste", nbre_allum, "allumettes")
    return nbre_allum, tirage


def ordi(nbre_allum, r):
    """Compute the optimal move using the Sprague-Grundy winning strategy."""
    tirage = valJeuAllumettesPremiersCoups(nbre_allum, r)
    if tirage > nbre_allum:
        for x in r:
            if x <= nbre_allum:
                tirage = x
                break

    nbre_allum -= tirage
    print("L'ordinateur a tiré", tirage, "allumettes")
    print("Il reste", nbre_allum, "allumettes")
    return nbre_allum, tirage


def animate_draw(tirage, x, y, tb, l):
    disparition(tirage, x, y, tb, l)
    reaparition(tirage, x, y, tb, l)
    disparition(tirage, x, y - (410 / 2) + 3 * l, tb, l)
    final(tirage, x, y, tb, l)


def play_match(nb, r, ta, tb):
    """Run a full interactive match between the player and the AI."""
    nbre_allum = nb
    l = 540 / (nb * 2)
    x = -400
    y = 100

    print(f"Nouvelle partie : {nb} allumettes | Coups autorisés : {r}")
    compteur(nb, ta)

    # AI decides who plays first so it stays in a winning position whenever possible
    jo = 0 if afficheJoueurStratGagnanteAllumettes([nbre_allum], r) == 2 else 1

    while nbre_allum > 0:
        if min(r) > nbre_allum:
            winner = 2 if jo % 2 == 0 else 1
            print("Le joueur a gagné !" if winner == 1 else "L'ordinateur a gagné !")
            QuiGagne(ta, winner)
            return

        if jo % 2 == 0:
            nbre_allum, tirage = joueur(nbre_allum, r)
            if tirage == 0:
                return
        else:
            nbre_allum, tirage = ordi(nbre_allum, r)

        animate_draw(tirage, x, y, tb, l)
        compteur(nbre_allum, ta)
        x += tirage * l * 3.3
        jo += 1

    jo += 1
    winner = 1 if jo % 2 == 0 else 2
    print("Le joueur a gagné !" if winner == 1 else "L'ordinateur a gagné !")
    QuiGagne(ta, winner)


def main():
    while True:
        clearscreen()
        config_ecran()

        ciel()
        sol()
        herbe()
        update()

        # Randomized subtraction rule set & starting pile size each round
        r = sorted({randint(1, 13) for _ in range(randint(2, 5))})
        while len(r) < 2:
            r = sorted(set(r) | {randint(1, 13)})
        nb = randint(14, 25)

        tb = Turtle()
        tb.hideturtle()
        ta = Turtle()
        ta.hideturtle()

        nb_thunder(nb, tb)

        tracer(1)
        play_match(nb, r, ta, tb)

        reponse = textinput("Fin de partie", "Voulez-vous rejouer ? (oui/non)")
        if reponse is None or reponse.strip().lower() not in ("oui", "o", "yes", "y"):
            print("Merci d'avoir joué !")
            bye()
            break


if __name__ == "__main__":
    main()
