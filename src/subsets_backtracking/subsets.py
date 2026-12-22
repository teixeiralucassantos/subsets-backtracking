"""Generating every subset (the power set) of a list of distinct
elements, built from scratch via backtracking - at each element in
turn, the search branches into including it and excluding it, and
every leaf of that binary decision tree is one distinct subset."""

from __future__ import annotations

__all__ = ["generate_all_subsets"]


def generate_all_subsets(elements: list[int]) -> list[list[int]]:
    """Returns every subset of `elements` (including the empty
    subset and the full list itself), as a list of lists.

    A single recursive helper walks `elements` index by index,
    carrying a `current` subset being built. At each index, two
    recursive calls are made: one that appends the current
    element to `current` before recursing (the "include" branch)
    and one that recurses without it (the "exclude" branch) - and
    both branches undo their own change to `current` afterward
    (backtracking) so the same list object can be reused across
    every branch of the search without needing to copy it at every
    step. A subset is only recorded - as a copy, since `current`
    keeps changing - once every element has been decided on,
    i.e. once the index reaches the end of `elements`.
    """
    all_subsets: list[list[int]] = []
    current: list[int] = []

    def backtrack(index: int) -> None:
        if index == len(elements):
            all_subsets.append(list(current))
            return

        current.append(elements[index])
        backtrack(index + 1)
        current.pop()

        backtrack(index + 1)

    backtrack(0)
    return all_subsets
