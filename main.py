from QL import QL
from DE import DE
from InOut import InOut
import cec2017
from cec2017.functions import f1,f2,f3,f4,f10

if __name__ == "__main__":
    io = InOut()
    algorithm = DE(iterations=1)
    ql = QL(algorithm, f10, 10000)
    ql.run()
