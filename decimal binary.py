def decimal_to_binary(n):
    return bin(n).replace("0b", "")
num=int(input("enter a number :"))
print(f"binary representation: {decimal_to_binary(num)}")