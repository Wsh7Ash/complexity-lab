# complexity-lab

**Status: partial.** This repository currently implements one piece of the
original plan: a reusable operation counter for instrumented algorithms. The
runner, growth fitting, charts, quiz and CLI described in the package docstring
were never implemented. This README describes only what exists.

## What is implemented

`complexity_lab.instrument.Counts` accumulates four counters — `comparisons`,
`swaps`, `probes` and `accesses` — so a single structure can serve sorting,
searching and hashing experiments.

It provides:

- in-place accumulation across phases with `Counts.add`;
- plain-dictionary serialisation with `Counts.to_dict` and
  `Counts.from_dict` (missing keys default to zero);
- `Counts.primary(algo)` for choosing the dominant counter when fitting
  growth: probes for algorithm names ending in `search` or `lookup`,
  comparisons otherwise (falling back to swaps).

## Usage

```python
from complexity_lab.instrument import Counts

counts = Counts(comparisons=12, swaps=4)
counts.add(Counts(comparisons=3, probes=1))
print(counts.to_dict())
# {'comparisons': 15, 'swaps': 4, 'probes': 1, 'accesses': 0}
```

## Requirements

Python 3.11 or newer. There are no runtime dependencies.

## Testing

```bash
python -m pytest
```

The suite covers accumulation, serialisation round-trips, default handling and
the primary-counter rule.

## What is missing

The package docstring describes an interactive lab that runs instrumented
algorithms on inputs of growing size, fits the growth class, renders ASCII and
HTML charts and runs a predict-then-check quiz. None of that is present. The
`complexity_lab.cli:main` entry point declared in earlier metadata did not
exist, so it has been removed rather than left dangling.

Adding the runner and fitting layer would be new work, not a repair, and would
need its own scope: which algorithms, which input generators, which fitting
method, and how measurement noise is reported.

## Limitations

- A single module with one dataclass; not a usable teaching tool on its own.
- `primary()` is a naming heuristic, not a model of an algorithm's cost.
- The counters are unweighted and unsynchronised; concurrency is out of scope.

## License

MIT. See `LICENSE`.
