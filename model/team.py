from dataclasses import dataclass
from model.salary import Salary

@dataclass
class Team:
    id: int
    year: int
    team_code: str
    name: str
    salary: Salary | None = None    # Mi permette di inizializzarlo ed evitare errori nel DAO

    @property
    def salary_pool(self) -> float:
        return self.salary.totale

    def __eq__(self, other):
        return isinstance(other, Team) and self.id == other.id

    def __str__(self):
        return f"[{self.team_code}] - {self.name}"

    def __repr__(self):
        return f"[{self.team_code}] - {self.name}"

    def __hash__(self) -> int:
        return hash(self.id)