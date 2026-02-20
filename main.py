from pyscript import document

def sign_up(e):

    username = document.getElementById("username").value
    password = document.getElementById("password").value
    output = document.getElementById("output")

    if username == "" or password == "":
        output.innerHTML = "Fill out all fields."
        return #to make sure that the user will fill everything out 

    if len(username) < 7:
        output.innerHTML = "Username must be at least 7 characters long."
        return #to make sure that the username in 7 characters long

    if len(password) < 10:
        output.innerHTML = "Password must be at least 10 characters long."
        return # to make sure that the password is at least 10 characters long

    if password.isdigit():
        output.innerHTML = "Password must contain at least one letter."
        return #to make sure that the password has letters

    if password.isalpha():
        output.innerHTML = "Password must contain at least one number."
        return #to make sure that the passworde has numbers

    output.innerHTML = "<b>Account Created!</b>"
