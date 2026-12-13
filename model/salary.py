from dataclasses import dataclass

@dataclass
class Salary:
    year: int
    team_id: int
    totale: float

    def __eq__(self, other):
        return isinstance(other, Salary) and self.team_id == other.team_id

    def __str__(self):
        return f"[{self.team_id}] - {self.totale}"

    def __repr__(self):
        return f"[{self.team_id}] - {self.totale}"

    def __hash__(self) -> int:
        return hash(self.team_id)