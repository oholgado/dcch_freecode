def get_bingo_letter(n):

    match n:

        case range(1, 15):
            print("B")
        case range(16, 30):
            print("I")
        case range(31, 45):
            print("N")
        case range(46, 60):
            print("G")
        case range(61, 76):
            print("O")
    return n

get_bingo_letter(75)
get_bingo_letter(60)
get_bingo_letter(25)
get_bingo_letter(38)
get_bingo_letter(11)
