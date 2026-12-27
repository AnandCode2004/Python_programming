# python Demo1.py 11 21
import sys

def main():

    if(len(sys.argv) != 3):
        print("INvalid no of argument")
        return
    
    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1 / No2

    print("Division is : ", Ans)

    
if __name__ == "__main__":
    main()