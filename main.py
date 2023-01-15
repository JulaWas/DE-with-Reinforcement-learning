from QL import QL
from DE import DE
import cec2017
from cec2017.functions import f1

if __name__ == "__main__":
    algorithm = DE(iterations=1)
    ql = QL(algorithm, 100)
    ql.run()
