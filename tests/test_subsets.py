import random
from itertools import combinations

from subsets_backtracking import generate_all_subsets


def _normalize(subsets):
    return sorted(sorted(subset) for subset in subsets)


def _brute_force(elements):
    result = []
    for size in range(len(elements) + 1):
        for combo in combinations(elements, size):
            result.append(list(combo))
    return result


class TestGenerateAllSubsets:
    def test_a_classic_three_element_example(self):
        expected = [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
        assert _normalize(generate_all_subsets([1, 2, 3])) == _normalize(expected)

    def test_an_empty_list_has_only_the_empty_subset(self):
        assert generate_all_subsets([]) == [[]]

    def test_a_single_element(self):
        assert _normalize(generate_all_subsets([5])) == _normalize([[], [5]])

    def test_the_total_count_is_two_to_the_n(self):
        assert len(generate_all_subsets([1, 2, 3, 4])) == 16

    def test_every_subset_is_distinct(self):
        subsets = generate_all_subsets([1, 2, 3])
        normalized = [tuple(sorted(s)) for s in subsets]
        assert len(normalized) == len(set(normalized))


class TestRandomStressAgainstItertoolsCombinations:
    def test_many_random_input_sizes_match_an_independent_reference(self):
        """The core correctness property: the backtracking
        include/exclude search must produce exactly the same set
        of subsets as an independent reference built from
        itertools.combinations over every possible size, across
        many random input lengths."""
        rng = random.Random(1)
        for _ in range(150):
            n = rng.randint(0, 6)
            elements = list(range(n))
            assert _normalize(generate_all_subsets(elements)) == _normalize(
                _brute_force(elements)
            )
