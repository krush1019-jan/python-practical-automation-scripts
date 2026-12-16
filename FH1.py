def count_rec():
    f = open("STUDENT.txt", "r")
    records = f.readlines()
    f.close()

    result = list(filter(
        lambda x: float(x.split(",")[2]) > 75,
        records
    ))

    list(map(lambda x: print(x.strip()), result))
    print("Number of students scoring above 75%:", len(result))

count_rec()
