def scale_image(size, scale):

    size_split = size.split("x")
    print(size_split)
    size_split[0] = int(size_split[0]) * scale
    size_split[1] = int(size_split[1]) * scale
    size_split[0] = int(size_split[0]) 
    size_split[1] = int(size_split[1]) 
    size_split[1] = str(size_split[1])
    size_split[0] = str(size_split[0])
    separator = "x"
    size = separator.join(size_split)
    print(size)
    return size

scale_image("800x600", 2)
scale_image("100x100", 10)
scale_image("1024x768", 0.5)
scale_image("300x200", 1.5)
