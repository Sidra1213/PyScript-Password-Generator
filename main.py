import random
from document import getElementById

def toggle_custom_input(event):
    choice = getElementById("choice").value
    custom_div = getElementById("custom-pass-group")
    
    if choice == "y":
        custom_div.classList.remove("hidden")
    else:
        custom_div.classList.add("hidden")

def process_form(event):
    email = getElementById("email").value
    choice = getElementById("choice").value
    output_box = getElementById("output-display")
    
    if not email:
        output_box.innerText = "Please enter an email first!"
        return

    result_text = f"your email is : {email}\n"

    if choice == "y":
        custom_password = getElementById("custom-password").value
        password = custom_password if custom_password else "Blank Password"
        result_text += f"your password is : {password}"

    elif choice == "n":
        # Yahan string ke shuru mein r lagaya hai taake warning khatam ho jaye
        characters = r"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()_+=-<>?/\|"
        password_length = 8
        password = ""
        for i in range(password_length):
            password = password + random.choice(characters)
        
        result_text += f"your random password is : {password}"
    
    else:
        result_text += "invalid choice"

    output_box.innerText = result_text