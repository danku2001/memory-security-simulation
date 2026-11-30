# Memory Security Simulation

A Python simulation of page replacement in a small memory model. The experiment compares a deterministic distance-based eviction rule with a randomized version.

## Files

- `simulation.py`: memory access and page replacement logic.
- `attack_demo.py`: compares target page eviction over 20 trials for each rule.

## Run

Requires Python 3. No external packages are needed.

```bash
python attack_demo.py
```

The simulation uses five frames and 100 possible pages. The randomized rule selects the distance-based candidate 70% of the time and a random resident page otherwise. Results vary between runs. This is a simplified simulation, not a real operating system implementation.
