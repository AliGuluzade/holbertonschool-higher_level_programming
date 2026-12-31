#!/usr/bin/python3
def uppercase(c):
    for i in range(0, len(c)):
        if ord(c[i]) > 96 and ord(c[i]) < 123:
            print("{}".format(chr(ord(c[i])-32)), end="")
        else:
            print("{}".format(c[i]), end="")
    print()
