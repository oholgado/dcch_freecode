def find_pawn_moves(position):

    str_position = "".join(position)
    list_position = list(str_position)
    new_position = []
    if list_position[1] == "2":
        list_position.remove(list_position[1])
        list_position.append(list_position[0] + "4")
        list_position[0] = list_position[0] + "3"
    else: 
        number_int = (int(list_position[1]) + 1)
        number = str(number_int)
        list_position[0] = list_position[0] + number
        list_position.remove(list_position[1])

    position = list_position
    
    print(str_position)
    print(list_position)
    print(f'position is: {position}')

    return position

find_pawn_moves(["D4"])
find_pawn_moves(["B2"])
