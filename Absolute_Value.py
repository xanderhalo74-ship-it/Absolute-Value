def find(numb: int):
    if numb>=0:
        return numb
    else:
        return -numb
    
print("The absolute value of 67 is: " , find(-67))
print("The absolute value of -12345678901234567890 is: " , find(-12345678901234567890))