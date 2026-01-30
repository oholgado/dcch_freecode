def is_valid_hex(s):
    
    i = 0

    if s[0] != "#" or len(s) < 4 or len(s) > 7:
        print("False")
    else:
        while i < len(s):
            if s[i] not in ("#0123456789abcdefABCDEF"):
                print("False1")
                break
            i = i + 1
            if i == len(s):
                print("True")

    
    
    return s

is_valid_hex("#123")
is_valid_hex("#123abc")
is_valid_hex("#ABCDEF")
is_valid_hex("#0a1B2c")
is_valid_hex("#12G")
is_valid_hex("#1234567")
is_valid_hex("#12 3")
is_valid_hex("fff")

