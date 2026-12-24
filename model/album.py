from dataclasses import dataclass

@dataclass
class Album:
    id: int
    title: str
    durata_totale: float

    def __eq__(self, other):
        return isinstance(other, Album) and self.id == other.id

    def __hash__(self):
        return hash(self.id)

    def __str__(self):
        return f"{self.id} - {self.title}"

    def __repr__(self):
        return self.__str__()