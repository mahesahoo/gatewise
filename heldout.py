"""heldout.py: a second check, written before the notation fix was measured.

eval.py names the derivative miss, so fixing that miss and re-running eval.py
alone would be grading on a seen question. These queries were not used to
design the fix.

    python heldout.py
"""
from gatewise.bm25 import BM25
from gatewise.corpus import load

CASES = [
    # derivative wording, the thing the fix targets
    ("function whose second derivative is positive everywhere, how many local minima", (2025, 51)),
    ("critical point where first derivative equals zero and second derivative greater than zero", (2024, 15)),
    # everything else, to catch regressions
    ("expected number of die rolls until two even numbers in a row", (2024, 36)),
    ("updated average after adding one more data point", (2024, 34)),
    ("minimum swaps in quicksort with last element as pivot", (2024, 30)),
    ("z-score normalisation of income", (2024, 27)),
    ("variance of the square of a standard normal variable", (2025, 36)),
    ("python default mutable argument list append output", (2026, 16)),
    ("memoryless property of exponential distribution conditional probability", (2026, 34)),
    ("which search algorithms are not uninformed", (2026, 13)),
    ("b+ tree node pointer and data record pointer size", (2026, 32)),
    ("ridge regression true statement", (2026, 37)),
    # must return nothing
    ("best laptop for machine learning students", None),
    ("how to cook rice in a pressure cooker", None),
    ("what is retrieval augmented generation", None),
]


def main():
    index = BM25(load())
    answerable = [c for c in CASES if c[1]]
    empty = [c for c in CASES if not c[1]]
    h1 = h3 = 0
    for q, want in answerable:
        got = [(d["year"], d["qno"]) for d in index.top(q, k=3)]
        h1 += got[:1] == [want]
        h3 += want in got
        print(f"  {'hit ' if want in got else 'miss'} {q[:62]:<62} {got}")
    ok = 0
    for q, _ in empty:
        got = [(d["year"], d["qno"]) for d in index.top(q, k=3)]
        ok += not got
        print(f"  {'ok  ' if not got else 'FALSE HIT'} {q[:62]:<62} {got}")
    n = len(answerable)
    print(f"\n  hit@1 {h1}/{n}   hit@3 {h3}/{n}   correctly empty {ok}/{len(empty)}\n")


if __name__ == "__main__":
    main()
