import math 
import random 



# The Bin Packing with Genitic Algorithm 

def fitness_function(perm, items, bin_capacity):
    bins = decode(perm, items, bin_capacity)
    return sum((load / bin_capacity) ** 2 for load, _ in bins) / len(bins)

def Lower_Bound(items, bin_capacity):
    total_weight = sum(items)
    return math.ceil(total_weight / bin_capacity)
def crossover(parent1, parent2):
    n = len(parent1)
    a, b = sorted(random.sample(range(n + 1), 2))
    child = [None] * n
    child[a:b] = parent1[a:b]                                   
    used = set(parent1[a:b])
    fill = [g for g in parent2[b:] + parent2[:b] if g not in used]  
    for pos, g in zip(list(range(b, n)) + list(range(a)), fill):
        child[pos] = g
    return child
def mutate(solution, mutation_rate):
    for i in range(len(solution)):
        if random.random() < mutation_rate:
            j = random.randint(0, len(solution) - 1)
            solution[i], solution[j] = solution[j], solution[i]
    return solution

def decode(perm, items, bin_capacity):
    bins = []                                   
    for i in perm:
        w = items[i]
        for b in bins:                          
            if b[0] + w <= bin_capacity:
                b[0] += w
                b[1].append(i)
                break
        else:
            bins.append([w, [i]])               
    return bins
def count_bins(perm, items, bin_capacity):
    return len(decode(perm, items, bin_capacity))


def first_fit_decreasing(items, bin_capacity):
    order = sorted(range(len(items)), key=lambda i: items[i], reverse=True)
    return order, count_bins(order, items, bin_capacity)

def genetic_algorithm(items, bin_capacity, population_size, generations, mutation_rate,
                      elite=2, tournament_size=3, patience=50):
    n = len(items)
    lower = Lower_Bound(items, bin_capacity)
    cache = {}

    def fit(p):
        key = tuple(p)
        if key not in cache:
            cache[key] = fitness_function(p, items, bin_capacity)
        return cache[key]

    ffd_order, _ = first_fit_decreasing(items, bin_capacity)
    population = [ffd_order] + [random.sample(range(n), n) for _ in range(population_size - 1)]
    best, stale = max(population, key=fit), 0

    for generation in range(generations):
        population.sort(key=fit, reverse=True)
        new_population = population[:elite]                         
        while len(new_population) < population_size:
            p1 = max(random.sample(population, tournament_size), key=fit)   
            p2 = max(random.sample(population, tournament_size), key=fit)
            new_population.append(mutate(crossover(p1, p2), mutation_rate))
        population = new_population

        current = max(population, key=fit)
        if fit(current) > fit(best) + 1e-12:
            best, stale = current, 0
        else:
            stale += 1
        if count_bins(best, items, bin_capacity) == lower or stale >= patience:
            break

    return best, count_bins(best, items, bin_capacity)



# Setting the test parts 

bins_capacity = 10
number_of_items = 20
items = [random.randint(1, bins_capacity) for _ in range(number_of_items)]
print("The bin capacity is: ", bins_capacity)
print("#"*40)
print("The number of items is: ", number_of_items)
print("#"*40)
print("The items are: ", items)
print("#"*40)
print("The lower bound is: ", Lower_Bound(items, bins_capacity))
print("#"*40)
print("The first fit decreasing solution is: ", first_fit_decreasing(items, bins_capacity))
print("#"*40)
print("The genetic algorithm solution is: ", genetic_algorithm(items, bins_capacity, population_size=50, generations=100, mutation_rate=0.1))