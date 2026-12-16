
def countRec(Author):
    f = open("Book.txt", "r")
    records = f.readlines()
    f.close()

    records = list(filter(
        lambda x: x.strip() != "" and
        not x.lower().startswith("book"),
        records
    ))

    result = list(filter(
        lambda x: x.strip().rsplit(",", 2)[1].strip().lower()
        == Author.strip().lower(),
        records
    ))

    return len(result)


author = input("Enter author name: ")
print("Number of books:", countRec(author))
