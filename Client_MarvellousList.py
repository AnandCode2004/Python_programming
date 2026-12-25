import MarvellousList

def main():
    Data = []   

    Size = int(input("Enter number of Elements : "))

    print("Please enter the elements : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    Ans = MarvellousList.Summation(Data)
    print("Summation is : " , Ans)


if __name__ == "__main__":
    main()   











    #push in github as moudules in py