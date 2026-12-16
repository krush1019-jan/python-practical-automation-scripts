
def add_record():
    code = input("Enter player code: ")
    name = input("Enter player name: ")
    country = input("Enter country: ")
    runs = input("Enter total runs: ")

    record = ",".join(map(
        lambda x: x.strip(),
        [code, name, country, runs]
    ))

    f = open("players.txt", "a")
    f.write("\n" + record)
    f.close()

    print("Record added successfully.")

add_record()
