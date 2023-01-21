from QL import QL
from DE import DE
import cec2017
from cec2017.functions import f1,f2,f3,f4,f10

if __name__ == "__main__":
    # Uruchomienie algorytmu QL z DE

    algorithm = DE()
    ql = QL(algorithm, f10, 10000)
    ql.run()

    # Uruchomienie algorytmu DE z przykładowymi parametrami

    # de = DE(iterations=100)
    # print(de.io.getAction(185))
    # de.run(185, f10, 10000)
