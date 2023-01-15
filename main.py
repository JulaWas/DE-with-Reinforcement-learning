from QL import QL
from DE import DE
import cec2017
from cec2017.functions import f1,f2,f3,f4,f10

if __name__ == "__main__":
    # algorithm = DE(iterations=1)
    # ql = QL(algorithm, f10, 25)
    # ql.run()

    algorithm = DE(iterations=10000)
    action = 32031
    print(algorithm.io.getAction(action))
    algorithm.run(action, f1)

    print(f1(algorithm.generatePopulation(algorithm.size, f1)[0]))
