class InOut():
    def saveQTable(self, qtable):
        with open(r'qtable.txt', 'w') as handle:
            for row in qtable:
                for item in row:
                    handle.write("%.24f " % item)
                handle.write("\n")

    def readQTable(self):
        qtable = []
        try:
            with open(r'qtable.txt', 'r') as handle:
                for line in handle:
                    row = line.split()
                    row = [float(item) for item in row]
                    qtable.append(row)
            return qtable
        except FileNotFoundError:
            return None

    def saveState(self, state):
        with open(r'state.txt', 'w') as handle:
            handle.write("%i" % state)

    def readState(self):
        try:
            with open(r'state.txt', 'r') as handle:
                for line in handle:
                    state = int(line)
            return state
        except FileNotFoundError:
            return None
