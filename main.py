from InOut import InOut

if __name__ == "__main__":
    io = InOut()
    q = io.readQTable()
    s = io.readState()
    print(q)
    print(s)
