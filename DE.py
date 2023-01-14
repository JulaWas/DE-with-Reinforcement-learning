from random import choices, randint, random
from typing import List, Callable, Tuple
import time, random, math
import itertools
import numpy as np

from population import StateAction

import cec2017
import numpy as np

from cec2017.functions import f3

Genome = List[float]
Population = List[Genome]


FitnessFunc = Callable[[Genome], float]


class DE:
    def __init__(self, size, Pcr, F, cross_type, iterations=13, mut_type="best"):
        self.io = StateAction()
        self.size = size
        self.length = self.io.getLength()
        self.iterations = iterations
        self.Pcr = Pcr
        self.F = F
        self.mode = cross_type
        self.mut_type = mut_type
        self.success = 0

    def chooseRandomAction(self):
        return randint(0, self.io.numberOfActions()-1)

    def numberOfStates(self):
        return self.io.numberOfStates()

    def getFirstState(self):
        return self.io.getState(0)

    def numberOfActions(self):
        return self.io.numberOfActions()

    def getMode(self):
        return "bin" if self.mode == 0 else "exp"

    # Generates 1 random genome
    def generateGenome(self) -> Genome:
        return [random.uniform(0, 1) for _ in range(self.length)]

    # Generates a population of random genomes with predefined size
    def generatePopulation(self, size: int) -> Population:
        population = self.io.readPopulation()

        return population if population is not None else [self.generateGenome() for _ in range(size)]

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
            raise ValueError("different lengths")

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

    def checkBounds(self, mutant: Genome) -> Genome:
        for i in range(len(mutant)):
            if 1 > mutant[i] > 0:
                pass
            elif mutant[i] > 1:
                mutant[i] = 1
            else:
                mutant[i] = 0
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

    def checkQuality(self, genome: Genome, fitness_func: FitnessFunc) -> float:
        return fitness_func(genome)

    def successRate(self) -> int:
        return self.success / self.iterations * 100

    # Runs DE algorithm
    def run(self, fitness_func: FitnessFunc = None) -> Tuple[Population, int, float]:
        population = self.generatePopulation(self.size)
        cross_func = self.crossoverEXP if self.mode == "exp" else self.crossoverBIN

        for i in range(self.iterations):

            # if self.mut_type == "best":
            population = sorted(population, key=lambda genome: fitness_func(genome), reverse=True)

            for j in range(int(len(population) / 2) - 1):
                parent = self.selectBest(population, fitness_func, 1)
                rand = self.selectRand(population, 2)
                mutant = self.checkBounds(self.mutation(parent[0], rand[0], rand[1], F))
                offspring = cross_func(parent[0], mutant, Pcr)
                if self.checkQuality(parent[0], fitness_func) < self.checkQuality(offspring, fitness_func):
                    population += [offspring]
                    population.remove(parent[0])
                    self.success += 1
        self.io.savePopulation(population)
        return population, i, self.calculateDistance(population), self.successRate()


size = 5      # Population size
# genes = 10      # genome length
# T = 10     # number of iterations
Pcr = 0.1    # crrossover probability
F = 0.2    # scaling factor

start = time.time()

diff = DE(size=size, Pcr=Pcr, F=F, cross_type="exp")
population, generations, dist, succ = diff.run(fitness_func=f3)
end = time.time()

print(f"number of generations: {generations}")
print(f"best sol: {population[0]}")
print(f"time: {end-start}s")
print(f"Distance: {dist}")
print(f"Success: {succ}")
