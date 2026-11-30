import random
ram = []
MAX_FRAMES = 5
NUM_PAGES = 100
page_faults = 0

#Calculates the circular distance between the requested page and a resident page
def calculate_distance(p_in, p_resident):
    diff = abs(p_in - p_resident)
    distance = min(diff, NUM_PAGES - diff)
    return distance

# Selects which page to evict from RAM by finding the one with the maximum distance
def choose_page_to_evict_original(p_in):
    max_distance = -1
    page_to_remove = None

    for page_in_ram in ram:
        distance = calculate_distance(p_in, page_in_ram)
        if distance > max_distance:
            max_distance = distance
            page_to_remove = page_in_ram
            
    return page_to_remove

# Part 1.3 - Patched eviction logic with entropy
def choose_page_to_evict_patched(p_in):
    max_distance = -1
    page_to_remove = None

    for page_in_ram in ram:
        distance = calculate_distance(p_in, page_in_ram)
        if distance > max_distance:
            max_distance = distance
            page_to_remove = page_in_ram
            
    if random.random() < 0.7:
        return page_to_remove
    else:
        return random.choice(ram)
    
# Manages page access, handles hits/misses, and coordinates page eviction if RAM is full
def access(page, patched=False):
    global page_faults
    if page in ram:
        print("HIT")
    else:
        print("MISS")
        page_faults += 1

        if len(ram) < MAX_FRAMES:
            ram.append(page)
        else:
            if patched:
                page_to_remove = choose_page_to_evict_patched(page)
            else:
                page_to_remove = choose_page_to_evict_original(page)
                
            ram.remove(page_to_remove)
            print("Evicted:", page_to_remove)

            ram.append(page)

    print("RAM:", ram)