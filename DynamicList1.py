def main():
    Data = []   #empty list

    Size = int(input("Enter number of Elements : "))

    print("Please enter the elements : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("User enetered data : ",Data)

if __name__ == "__main__":
    main()  