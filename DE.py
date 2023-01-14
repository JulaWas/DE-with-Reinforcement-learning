from random import choices, randint, random
from typing import List, Callable, Tuple
import time, random, math
import itertools
import numpy as np

from population import StateAction

# import cec2017
# import numpy as np

# from cec2017.functions import f1

# UPPER_BOUND = 100
# DIMENSIONALITY = 10
# #wylosuj punkt x:
# x = np.random.uniform(-UPPER_BOUND, UPPER_BOUND, size=DIMENSIONALITY)

# #wyznacz ocenę x
# q = f1(x)
# print('q(x) = %.6f' %q)

Genome = List[float]
Population = List[Genome]


FitnessFunc = Callable[[Genome], float]


class DE:
    def __init__(self, size, Pcr, F, cross_type, iterations=10, mut_type="rand", length=2):
        self.io = StateAction()
        self.size = size
        self.length = length
        self.iterations = iterations
        self.Pcr = Pcr
        self.F = F
        self.mode = cross_type
        self.mut_type = mut_type

    def chooseRandomAction(self):
        return randint(0, self.io.numberOfActions()-1)

    def numberOfStates(self):
        pass

    def getFirstState(self):
        pass

    def numberOfActions(self):
        return self.io.numberOfActions()

    def getMode(self):
        return "bin" if self.mode == 0 else "exp"

    # Generates 1 random genome
    def generateGenome(self, length: int) -> Genome:
        return [random.uniform(0, 1) for _ in range(length)]

    # Generates a population of random genomes with predefined size
    def generatePopulation(self, size: int, length: int) -> Population:
        population = self.io.readPopulation()

        return population if population is not None else [self.generateGenome(length) for _ in range(size)]

    # Selects best genomes from population based on fitness function
    def selectRand(self, population: Population, number_of_units=1) -> Population:
        return choices(population=population, k=number_of_units)

    def selectBest(self, population: Population, fitness_func: FitnessFunc, number_of_units=1) -> Population:
        return choices(
            population=population,
            weights=[fitness_func(gene) for gene in population],
            k=number_of_units
            )

    # makes an EXPonense crossover genome
    def crossoverEXP(self, original: Genome, mutant: Genome, Pcr: float) -> Genome:
        if len(original) != len(mutant):
            raise ValueError()

        length = len(original)
        if length < 2:
            return original, mutant

        offspring = []

        for i in range(length):
            if random.uniform(0, 1) < Pcr:
                offspring.append(mutant[i])
            else:
                offspring.append(original[i])
        return offspring

    # makes a BINary crossover genome
    def crossoverBIN(self, original: Genome, mutant: Genome, Pcr: float) -> Genome:
        length = len(original)
        index = randint(0, length-1)
        cloned = 0
        offspring = original
        while cloned < length:
            if random.uniform(0, 1) < self.Pcr:
                offspring[index] = mutant[index]
                cloned += 1
                index += 1
                if index == length - 1:
                    index = 0
            else:
                break

    # Mutates a genome
    def mutation(self, original: Genome, genome1: Genome, genome2: Genome, F: float) -> Genome:
        length = len(genome1)
        mutant = []
        for i in range(length):
            mutant.append(original[i] + F * (genome1[i] - genome2[i]))
        return mutant

    # Calculates avarage distance between elements
    def calculateDistance(self, population: Population) -> float:
        total_dist = 0
        pairs = 0
        for p, q in itertools.combinations(population, 2):
            total_dist += math.dist(p, q)
            pairs += 1
        dist = total_dist/pairs
        return dist

    def calculateReward(self):
        pass

    # Runs DE algorithm
    def run(self, fitness_func: FitnessFunc = None) -> Tuple[Population, int, float]:
        population = self.generatePopulation(self.size, self.length)
        cross_func = self.crossoverEXP if self.mode == "exp" else self.crossoverBIN
        select = self.selectBest if self.mut_type == "best" else self.selectRand

        for i in range(self.iterations):

            for j in range(int(len(population) / 2) - 1):
                parent = select(population, 3)
                mutant = self.mutation(parent[0], parent[1], parent[2], F)
                offspring = cross_func(parent[0], mutant, Pcr)
                population += [offspring]
                population.remove(parent[0])

        print(population)
        self.io.savePopulation(population)
        return population, i, self.calculateDistance(population)


size = 5      # Population size
# genes = 10      # genome length
# T = 10     # number of iterations
Pcr = 0.8    # crrossover probability
F = 0.85    # scaling factor

start = time.time()

diff = DE(size=size, Pcr=Pcr, F=F, cross_type="exp")
population, generations, dist = diff.run()
end = time.time()

print(f"number of generations: {generations}")
print(f"best sol: {population[0]}")
print(f"time: {end-start}s")
print(f"Distance: {dist}")
