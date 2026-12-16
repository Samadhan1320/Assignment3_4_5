def multiplication(No1,No2):
    result = 0
    result = No1*No2
    return result


def main():
    value1 = int(input("Enter first No: "))
    value2 = int(input("Enter Second No: "))

    Ans = multiplication(value1,value2)
    print("Multiplication is: ", Ans)

if __name__ == "__main__":
    main()