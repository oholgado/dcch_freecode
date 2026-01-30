def separate_letters_and_numbers(s):
    
    s_arr = list(s)
    i = 0
    lenght = len(s_arr)
    print(s_arr)
    print(f'lenght en primera vuelta: {lenght}') 
    while i < (len(s_arr) - 1):
        if s_arr[i].isalpha() != s_arr[i + 1].isalpha():
            s_arr.insert((i + 1), "-")
            i += 1
            lenght += 1
            print(s_arr)
            print(f'lenght: {lenght}')
            print(f'i de insercion: {i}')
        i += 1
        print(f'i: {i}')
        
    
    s = "".join(s_arr)
    print(s_arr)
    print(s)
    return s 

separate_letters_and_numbers("ABC12F")
separate_letters_and_numbers("Route6a")
separate_letters_and_numbers("H3LL0W0RLD")
separate_letters_and_numbers("a1b2c3d4")
