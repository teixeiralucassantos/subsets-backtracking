# subsets-backtracking

Generating every subset (the power set) of a list of distinct
elements, built entirely from scratch via backtracking.

## Decisions worth knowing

- **At each element in turn, the search branches into including
  it and excluding it** - this binary decision tree has exactly
  `2^n` leaves for `n` elements, and every leaf is one distinct
  subset, so the full power set falls out automatically without
  any special-casing by subset size.
- **A single mutable `current` list is shared across every branch
  of the search, appended to and popped from as the recursion
  enters and leaves each branch** (true backtracking) - this avoids
  copying the list at every recursive call; a subset is only
  recorded as a *copy* of `current` once a full decision has been
  made for every element, since `current` itself keeps changing
  after that point.
- **A subset is recorded once the index reaches the end of the
  input list**, regardless of which elements were included along
  the way - this is what makes the empty subset and the full
  subset both naturally appear as two of the `2^n` leaves, with no
  special base case needed for either.

## Usage

```python
from subsets_backtracking import generate_all_subsets

generate_all_subsets([1, 2, 3])
# [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]  (order may vary)
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a pizza-topping-
combinations scenario, the classic three-element example, the
`2^n` count property, distinctness of every generated subset, and
150 random input sizes matched (as sets of sorted subsets, since
exact output order is not guaranteed) against an independent
reference built from `itertools.combinations` over every possible
subset size.

- `test_many_random_input_sizes_match_an_independent_reference`
  is the strongest available correctness check - confirming the
  backtracking include/exclude search produces exactly the same
  set of subsets as enumerating every size with
  `itertools.combinations`, across many random input lengths.

## Known limitations

- Assumes every element in the input list is distinct; a list
  with duplicate elements will produce duplicate subsets in the
  output (the classic "subsets II" variant that deduplicates such
  output is not implemented here).
- Returns subsets as plain lists in the order elements were
  encountered, not sorted; a caller wanting a canonical
  representation should sort each subset itself, as the tests and
  demo above do for comparison purposes.
