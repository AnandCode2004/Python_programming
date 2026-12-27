def Summmation(Values):         #positional
    print("Values form summation function : ",Values)


def main():
    Data = []   

    Size = int(input("Enter number of Elements : "))

    print("Please enter the elements : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    Summmation(Data)            #positional

if __name__ == "__main__":
    main()  