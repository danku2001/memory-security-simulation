from simulation import access, ram, NUM_PAGES

# Generates a page that is maximally distant from the target page
def generate_attack_sequence(target_page):
    return (target_page + NUM_PAGES // 2) % NUM_PAGES

target = 50
attack_page = generate_attack_sequence(target)

ram.clear()
ram.extend([10, 20, 50, 70, 90])


success_count = 0
runs = 20

# Original (should be 20/20)
success_count_orig = 0

for i in range(runs):
    ram.clear()
    ram.extend([10, 20, 50, 70, 90])

    attack_page = generate_attack_sequence(50)
    access(attack_page, patched=False)

    if 50 not in ram:
        success_count_orig += 1

print("Original evictions:", success_count_orig, "out of", runs)


success_count = 0
runs = 20

for i in range(runs):
    ram.clear()
    ram.extend([10, 20, 50, 70, 90])

    attack_page = generate_attack_sequence(50)

    access(attack_page, patched=True)

    if 50 not in ram:
        success_count += 1

print("Successful target evictions:", success_count, "out of", runs)