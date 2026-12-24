from dataclasses import dataclass

@dataclass
class Connections:
    album_id1: float
    album_id2: float

    def __eq__(self, other):
        return isinstance(other, Connections) and self.album_id1 == other.album_id1

    def __hash__(self):
        return hash(self.album_id1)

    def __str__(self):
        return f"{self.album_id1} - {self.album_id2}"

    def __repr__(self):
        return self.__str__()