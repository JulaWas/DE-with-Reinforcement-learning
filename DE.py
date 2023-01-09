from random import choices, randint, randrange, random
from typing import List, Callable, Tuple
from collections import namedtuple
from functools import partial
import time


# Np = 5      # Population size
# T = 100     # number of iterations
# Pc = 0.8    # crrossover probability
# F = 0.85    # scaling factor


Genome = List[int]
Population = List[Genome]
Item = namedtuple('Item', ['name', 'value', 'weight'])
FitnessFunc = Callable[[Genome], int]
PopulateFunc = Callable[[], Population]
SelectionFunc = Callable[[Population, FitnessFunc], Tuple[Genome, Genome]]
CrossoverFunc = Callable[[Genome, Genome], Tuple[Genome, Genome]]
MutationFunc = Callable[[Genome], Genome]

items = [
    Item('laptop', 500, 2200),
    Item('headphones', 150, 160),
    Item('coffe mugg', 60, 350),
    Item('notepad', 40, 333),
    Item('water boa', 30, 192),
]


# Generates 1 random genome
def generateGenome(length: int) -> Genome:
    return [randint(0, 1) for _ in range(length)]


# Generates a population of random genomes with predefined size
def generatePopulation(size: int, length: int) -> Population:
    return [generateGenome(length) for _ in range(size)]


# Calculates weight and value for given genome
def fitness(genome: Genome, items: [Item], weight_limit: int) -> int:
    if len(genome) != len(items):
        raise ValueError()

    weight = 0
    value = 0

    for i, item in enumerate(items):
        if genome[i] == 1:
            weight += item.weight
            value += item.value

            if weight > weight_limit:
                return 0
    return value


# Selects best genomes from population based on fitness function
def selectUnit(population: Population, fitness_func: FitnessFunc, number_of_units=1) -> Population:
    return choices(
        population=population,
        weights=[fitness_func(gene) for gene in population],
        k=number_of_units
    )


# makes a crossover genome
def singlePointCrossover(a: Genome, b: Genome) -> Tuple[Genome, Genome]:
    if len(a) != len(b):
        raise ValueError()

    length = len(a)
    if length < 2:
        return a, b

    p = randint(1, length - 1)
    return a[0:p] + b[p:], b[0:p] + a[p:]


# Mutates a genome
def mutation(genome1: Genome, genome2: Genome, genome3: Genome, F=0.85) -> Genome:
    length = len(genome1)
    trial = []
    for i in range(length):
        trial.append(int(round(genome1[i] + F * (genome2[i] - genome3[i]), 1)))
    return trial


# Runs DE algorithm
def run(
    populate_func: PopulateFunc,
    fitness_func: FitnessFunc,
    fitness_limit: int,
    selection_func: SelectionFunc = selectUnit,
    cross_func: CrossoverFunc = singlePointCrossover,
    mut_func: MutationFunc = mutation,
    generation_limit: int = 100
) -> Tuple[Population, int]:
    population = populate_func()

    for i in range(generation_limit):
        population = sorted(population, key=lambda genome: fitness_func(genome), reverse=True)

        if fitness_func(population[0]) >= fitness_limit:
            break

        next_generation = population[0:2]

        for j in range(int(len(population) / 2) - 1):
            print("selecting")
            parent = selection_func(population, fitness_func, 3)
            print("mutating")
            mutant = mut_func(parent[0], parent[1], parent[2])
            print("crossing")
            offspring_a, offspring_b = cross_func(parent[0], mutant)
            next_generation += [offspring_a, offspring_b]

        population = next_generation

    return population, i


start = time.time()
population, generations = run(
    populate_func=partial(generatePopulation, size=10, length=len(items)),
    fitness_func=partial(fitness, items=items, weight_limit=3000),
    fitness_limit=740,
    generation_limit=100
)
end = time.time()


def genome_to_items(genome: Genome, items: [Item]) -> [Item]:
    result = []
    for i, item in enumerate(items):
        if genome[i] == 1:
            result += [item.name]

    return result


print(f"number of generations: {generations}")
print(f"best sol: {genome_to_items(population[0], items)}")
print(f"time: {end-start}s")
