import random

stages=[ """
  +---+
  |   |
      |
      |
      |
      |
=========
""",

    # Stage 1 - 5 lives remaining
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",

    # Stage 2 - 4 lives remaining
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",

    # Stage 3 - 3 lives remaining
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",

    # Stage 4 - 2 lives remaining
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",

    # Stage 5 - 1 life remaining
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",

    # Stage 6 - 0 lives remaining
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]

w_l=["aardvark", "baboon", "camel"]
live=6

c_w=random.choice(w_l)
print(c_w)

ph=""
w_le=len(c_w)
for p in range(w_le):
    ph += "_"
print(ph)

g_o= False
c_l= []

while not  g_o:
    g= input("Guess a letter  ").lower()
    # print(g)

    d=""

    for l in c_w:
        if l == g:
            # print("right")
            d += l
            c_l.append(g)
        elif l in c_l:
            d += l
        else:
            # print("wrong")
            d += "_"

    print(d)

    if g not in c_w:
        live -= 1
        if live == 0:
            g_o =True
            print("You loose")



    if "_" not in d:
        g_o=True
        print("You win")

    print(stages[live])

