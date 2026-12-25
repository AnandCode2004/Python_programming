from functools import reduce

CheckEven = lambda No: (No % 2 == 0)

Increment = lambda No: No+1

Addition = lambda A,B: A+B

def main():
    Data = [1,2,3,4,5,6]

    print("Input data : ", Data)

    FData = list(filter(CheckEven, Data)) # CheckEven is the throwway function

    print("Data after filter : ", FData)

    MData = list(map(Increment,FData))

    print("Data after map : ",MData)

    RData = reduce(Addition,MData)

    print("Data after reduced : " , RData)


if __name__ == "__main__":
    main()