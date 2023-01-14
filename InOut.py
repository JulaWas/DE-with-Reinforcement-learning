class InOut():
    # Zapis tablicy Q do pliku
    def saveQTable(self, qtable):
        with open(r'qtable.txt', 'w') as handle:
            for row in qtable:
                for item in row:
                    handle.write("%.24f " % item)
                handle.write("\n")

    # Odczyt tablicy Q z pliku
    def readQTable(self):
        qtable = []
        try:
            with open(r'qtable.txt', 'r') as handle:
                for line in handle:
                    row = line.split()
                    row = [float(item) for item in row]
                    qtable.append(row)
            return qtable
        # Jeżeli nie ma pliku zwracany jest None
        except FileNotFoundError:
            return None

    # Zapis stanu do pliku
    def saveState(self, state):
        with open(r'state.txt', 'w') as handle:
            handle.write("%i" % state)

    # Odczyt stanu z pliku
    def readState(self):
        try:
            with open(r'state.txt', 'r') as handle:
                for line in handle:
                    state = int(line)
            return state
        # Jeżeli nie ma pliku zwracany jest None
        except FileNotFoundError:
            return None
