print ("""
          
░██████╗░░█████╗░███╗░░░███╗███████╗
██╔════╝░██╔══██╗████╗░████║██╔════╝
██║░░██╗░███████║██╔████╔██║█████╗░░
██║░░╚██╗██╔══██║██║╚██╔╝██║██╔══╝░░
╚██████╔╝██║░░██║██║░╚═╝░██║███████╗
░╚═════╝░╚═╝░░╚═╝╚═╝░░░░░╚═╝╚══════╝
""")

print ("Welcome to my island!")
print("There are two doors of you. ☃ a red door and ☃ a blue door.")
doors = input ("Which door do you want to open?\n").lower()

if doors == "red" :
    print ("Great.Now you entered a room 👊")
    print ("you found three boxes : 🎁 White , 🎁 Green and 🎁 Black")
    box_choice = input ("Which box do you open : ").lower()
    if box_choice == "white" :
        print ("Oops! you opend box filled with snakes🐍🐍🐍 ")
    elif box_choice == "green" : 
        print ("Congratulations! you found the treasure💰💰💰")
    elif box_choice == "black" : 
        print ("Oops! you opend box filled with dogs🐕🐕🐕")
    else : 
        print("Invalid choice!🙊🙊🙊")
elif doors == "blue" : 
    print ("Oops.you opend a crocodile door.🐊🐊🐊")
    print ("Game Over!💣💣💣")
else:
    print("Invalid choice!🙊🙊🙊")