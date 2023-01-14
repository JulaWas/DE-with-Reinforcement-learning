from QL import QL
from DE import DE

if __name__ == "__main__":
    algorithm = DE(iterations=1000)
    ql = QL(algorithm)
    ql.run()
