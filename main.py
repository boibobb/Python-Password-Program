def Password():
    hasGuessedCorrectly = None
    password = "12345"
    inputt = input("Enter the password: ")
    if inputt == password:
        print("Correct!")
        hasGuessedCorrectly = True
    else:
        hasGuessedCorrectly = False

        while hasGuessedCorrectly == False:
            secondTry = input("Incorrect, try again: ")
            if (secondTry == password):
                print("Correct!")
                break
            else:
                continue
Password() 