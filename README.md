# Can I Still Afford Breakfast?

An entry for the make.fun bounty asking for the funniest one-line
excuse for hitting snooze.

The excuse treats those extra five minutes as an emergency budget
meeting: in the dream, the sleeper has just handed in their notice,
so waking up means facing the very practical question of whether
breakfast is still affordable. Sleep is no longer the point — a
quick check of the finances is.

## Running it

```sh
python3 main.py
```

The program checks that its line really is a single short sentence
asking for five more minutes, creates `/output` if needed, and writes
the excuse to `/output/entry.txt` with no trailing newline. It needs
nothing beyond the Python standard library and never touches the
network.
