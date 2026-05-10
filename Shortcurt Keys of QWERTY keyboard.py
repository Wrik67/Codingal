print("------------------------------------------------------")
print("--------------------Shortcuts keys--------------------")
print("------------------------------------------------------")
k = str(input("Do you want to know about Shortcurt keys of a keyboard? (yes/no) : "))
if k.lower() == "yes":
    print("1. Ctrl + C : Copy")
    print("2. Ctrl + V : Paste")
    print("3. Ctrl + X : Cut")
    print("4. Ctrl + Z : Undo")
    print("5. Ctrl + Y : Redo")
    print("6. Ctrl + A : Select All")
    print("7. Ctrl + S : Save")
    print("8. Ctrl + P : Print")
    print("9. Ctrl + F : Find")
    print("10. Ctrl + N : New Document")
    print("11. Ctrl + O : Open")
    print("12. Ctrl + W : Close")
    print("13. Ctrl + Q : Quit")
    print("14. Ctrl + B : Bold")

elif k.lower() == "no":
    print("Okay, have a nice day!")

else:
    print("Invalid input, please enter 'yes' or 'no'.")