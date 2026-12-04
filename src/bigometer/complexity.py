from dataclasses import dataclass


@dataclass(frozen=True)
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
