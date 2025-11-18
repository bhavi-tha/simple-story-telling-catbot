print("📘 Welcome to the Adventure Story Chatbot!")
print("You will choose your path and the story will continue...\n")

print("You are standing at a crossroads.")
choice1 = input("Do you want to go into the 'forest' or the 'cave'? ").lower()

if choice1 == "forest":
    print("\n🌲 You enter the forest and hear birds singing.")
    choice2 = input("You see a river. Do you want to 'follow' it or 'cross' it? ").lower()

    if choice2 == "follow":
        print("\n🚶 You follow the river and find a peaceful village. You are safe!")
    elif choice2 == "cross":
        print("\n💦 You try to cross the river but fall in! A fisherman rescues you. Adventure ends!")
    else:
        print("\n🤔 Invalid choice, the story ends.")

elif choice1 == "cave":
    print("\n🕳️ You enter the dark cave and hear strange noises.")
    choice2 = input("Do you want to 'explore' deeper or 'run' out? ").lower()

    if choice2 == "explore":
        print("\n🔦 You explore deeper and find hidden treasure! You win!")
    elif choice2 == "run":
        print("\n🏃 You run out safely, but the mystery remains unsolved.")
    else:
        print("\n🤔 Invalid choice, the story ends.")

else:
    print("\n😕 You didn't choose a valid path. The story ends here.")
