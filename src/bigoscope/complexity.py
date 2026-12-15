import math
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Complexity:
    n_power: int = 0
    log_power: int = 0

    def __str__(self) -> str:
        if self.n_power == 0 and self.log_power == 0:
            return "O(1)"

        parts: list[str] = []
        if self.n_power == 1:
            parts.append("n")
        elif self.n_power > 1:
            parts.append(f"n^{self.n_power}")

        if self.log_power == 1:
            parts.append("log n")
        elif self.log_power > 1:
            parts.append(f"log^{self.log_power} n")

        return f"O({' '.join(parts)})"

    def __mul__(self, other: "Complexity") -> "Complexity":
        return Complexity(
            n_power=self.n_power + other.n_power,
            log_power=self.log_power + other.log_power,
        )

    def __add__(self, other: "Complexity") -> "Complexity":
        return max(self, other)

    def evaluate(self, n: int) -> float:
        return n**self.n_power * math.log2(n) ** self.log_power


O1 = Complexity()
N = Complexity(1, 0)
LOG = Complexity(0, 1)
N_LOG_N = Complexity(1, 1)
