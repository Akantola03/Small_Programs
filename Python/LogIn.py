import csv

filename = "Users.csv"

def singup():
    user = input("Write your username: ")
    paswrd = input("Add password for user: ")

    with open(filename, "a", newline="", encoding="utf-8") as file:
        csv_writer = csv.writer(file)
        csv_writer.writerow([user, paswrd])
        
    print("a New User has been added!")



def login():
    user = input("username: ")
    paswrd = input("password: ")

    with open(filename, "r", newline="", encoding="utf-8") as file: 
        csv_reader = csv.reader(file)
        next(csv_reader)

        for row in csv_reader:
            if row[0] == user and row[1] == paswrd:
                return True
        return False


if __name__=="__main__":
    
    while True:
        print("1. Create New User\n2. Log In\n3. Quit")

        userinput = input('Choose action: ')

        if userinput == '1':
            singup()
            continue
        elif userinput == '2':
            if login() == False:
                print("LogIn failed. Try again.")
                continue
            else:
                print("LogIn succesfull!")
                break
        elif userinput == '3':
            break
        else:
            print("Wrong input! Choose again")
            continue

