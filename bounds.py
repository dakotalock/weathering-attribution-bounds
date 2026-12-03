#!/usr/bin/env python3
"""Sharp two-margin bounds on an allocation of positive charge equivalents."""
from dataclasses import dataclass
import csv
import math
from pathlib import Path


@dataclass(frozen=True)
class Margins:
    total: float
    silicate: float
    carbonate_route: float

    def __post_init__(self):
        if not (all(math.isfinite(x) for x in (self.total, self.silicate, self.carbonate_route))
                and 0 <= self.silicate <= self.total
                and 0 <= self.carbonate_route <= self.total):
            raise ValueError("Require finite, nonnegative margins no larger than total.")

    def bounds(self):
        return max(0, self.silicate + self.carbonate_route - self.total), min(
            self.silicate, self.carbonate_route)

    def witness(self, intersection):
        lo, hi = self.bounds()
        if not lo <= intersection <= hi:
            raise ValueError("Intersection is incompatible with margins.")
        return (
            (intersection, self.silicate - intersection),
            (self.carbonate_route - intersection,
             self.total - self.silicate - self.carbonate_route + intersection),
        )


def stratified(strata):
    """Use only on disjoint, independently closed accounting pools."""
    ranges = [m.bounds() for m in strata]
    return tuple(sum(row[j] for row in ranges) for j in (0, 1))


def partial_bounds(total, silicate_range, route_range):
    """Sharp for a fixed total and independent rectangular marginal ranges."""
    sl, sh = silicate_range
    al, ah = route_range
    if sl > sh or al > ah:
        raise ValueError("Reversed marginal range.")
    return Margins(total, sl, al).bounds()[0], Margins(total, sh, ah).bounds()[1]


def write_results(path):
    pairs = {
        "aligned": (Margins(100, 90, 85), Margins(100, 10, 15)),
        "opposed": (Margins(100, 90, 15), Margins(100, 10, 85)),
        "mixed": (Margins(100, 50, 50), Margins(100, 50, 50)),
    }
    with Path(path).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(("case", "scope", "total_eq", "silicate_eq", "carbonate_route_eq",
                    "lower_intersection_eq", "upper_intersection_eq", "evidence"))
        for label, parts in pairs.items():
            fields = tuple(sum(getattr(m, k) for m in parts)
                           for k in ("total", "silicate", "carbonate_route"))
            for i, m in enumerate(parts, 1):
                w.writerow((label, f"cell_{i}", m.total, m.silicate, m.carbonate_route,
                            *m.bounds(), "synthetic"))
            w.writerow((label, "pooled", *fields, *Margins(*fields).bounds(), "synthetic"))
            w.writerow((label, "separately_closed", *fields, *stratified(parts), "synthetic"))


if __name__ == "__main__":
    write_results(Path(__file__).with_name("examples.csv"))
