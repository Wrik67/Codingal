def Alphabet():
    capital_small = str(input("Do you want the Alphabets (A-Z) Capital letter or Small letter? Write Capital or Small: ")).strip()
    if capital_small.lower() == "capital":
        print("The Capital letters are: \n\tA  B  C  D  \n\tE  F  G  H  \n\tI  J  K  L  \n\tM  N  O  P  \n\tQ  R  S  T  \n\tU  V  W  X  \n\tY  Z.")
    elif capital_small.lower() == "small":
        print("The Small letters are: \n\ta  b  c  d  \n\te  f  g  h  \n\ti  j  k  l  \n\tm  n  o  p  \n\tq  r  s  t  \n\tu  v  w  x  \n\ty  z.")
    else:
        print("Invalid input. Please enter 'Capital' or 'Small'.")

def Number():
    ordinal_cardinal = str(input("Do you want the Numbers (1-10) Ordinal number or Cardinal number? Write Ordinal or Cardinal: ")).strip()
    if ordinal_cardinal.lower() == "ordinal":
        print("\n\tFirst \n\tSecond \n\tThird \n\tFourth \n\tFifth \n\tSixth \n\tSeventh \n\tEighth \n\tNinth \n\tTenth")
    elif ordinal_cardinal.lower() == "cardinal":
        print("\n\t1 \n\t2 \n\t3 \n\t4 \n\t5 \n\t6 \n\t7 \n\t8 \n\t9 \n\t10")
    else:
        print("Invalid input. Please enter 'Ordinal' or 'Cardinal'.")


choice = input("Do you want to know about the Numbers or Alphabets?: ")
if choice.lower() == 'alphabets':
    Alphabet()
elif choice.lower() == 'numbers':
    Number()
else:
    print("Invalid choice. Please enter Alphabets or Numbers")