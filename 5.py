def hash_display():
    f = open("matter.txt", "r")
    data = f.read()
    f.close()

    print("#".join(map(lambda x: x, data)))

hash_display()