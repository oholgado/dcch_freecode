def to_consonant_case(s):
    
#s = "nAme-tOrq"
    s_length = len(s);
    i = 0;

    s = s.replace("-", "_")

    while i < s_length:
        
   # if s[i].isalpha():

        if s[i] in "aeiouAEIOU":
            s = s.replace(s[i], s[i].lower())
        else:
            s = s.replace(s[i], s[i].upper())

   # else:
    #    if s[i] == "-":
    #        s[i] = "_"

        i = i + 1

#return s
    print(s)

to_consonant_case("nAme-tORq")
       
