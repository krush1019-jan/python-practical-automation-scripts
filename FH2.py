
def count_rec():
    f = open("STUDENT.txt", "r")
    records = f.readlines()
    f.close()

    records = list(filter(
        lambda x: x.strip() != "" and
        not x.lower().startswith("admission"),
        records
    ))

    result = list(filter(
        lambda x: float(x.strip().split(",")[2].strip().replace("%", "")) > 75,
        records
    ))

    list(map(lambda x: print(x.strip()), result))

    print("Number of students scoring above 75%:", len(result))

count_rec()
