def generate_all_permutations(arr):
    if len(arr) <= 1:
        return [arr]
    
    result = []
    for i in range(len(arr)):
        current = arr[i]
        remaining = arr[:i] + arr[i+1:]
        sub_permutations = generate_all_permutations(remaining)
        for perm in sub_permutations:
            result.append([current] + perm)
            
    return result

def tsp_bruteforce(distances):
    n = len(distances)
    if n == 0:
        return ([], 0)
    
    cities = list(range(n))
    
    other_cities = cities[1:]
    
    permutations = generate_all_permutations(other_cities)
    
    min_distance = float('inf') 
    best_route = []
    for perm in permutations:
        current_route = [0] + perm + [0]
        
        current_distance = 0
        for i in range(len(current_route) - 1):
            from_city = current_route[i]
            to_city = current_route[i+1]
            current_distance = current_distance + distances[from_city][to_city]

        if current_distance < min_distance:
            min_distance = current_distance
            best_route = current_route
            
    return best_route, min_distance

# Input 
distances = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

route, dist = tsp_bruteforce(distances)

print(f"Rute terbaik: {route}")
print(f"Jarak minimum: {dist}")