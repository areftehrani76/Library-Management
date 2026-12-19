print("="*60)
print("Welcome to the Library Management")
print("="*60)

Books = []

while True:
    print("1. Show Books")
    print("2. Add Books")
    print("3. Remove Books")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        if not Books:
            print("No Books")
        else :
            for i , b in enumerate(Books,1):
                print(f" list of Books : {i}. {b} \n")

    elif choice == 2:
        Books.append(input("Enter your Books: "))
        print("Books Added")

    elif choice == 3 :
        if not Books:
            print("List is empty")
        else :
            # print(Books)
            for i , b in enumerate(Books,1):
                print(f"{i}. {b}")
            num = int(input("Enter your choice: "))
            if 1 <= num <= len(Books):
                    Books.pop(num-1)
                    print("Books Removed")

    elif choice == 4:
        print("Exiting...")
        break
