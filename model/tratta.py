from dataclasses import dataclass
import datetime
from model.stazione import Stazione

@dataclass
class Tratta:
    s1: Stazione
    s2: Stazione
    distanza: float = 0.0
    tipo: str = "locale"
    durata: datetime.time = datetime.time(0, 0, 0)

    def __str__(self):
        return (f"Tratta: {self.s1.nome} - {self.s2.nome}, "
                f"distanza: {self.distanza} km, tipo: {self.tipo}, "
                f"tempo: {self.durata}")

    def __repr__(self):
        return (f"Tratta: {self.s1.nome} - {self.s2.nome}, "
                f"distanza: {self.distanza} km, tipo: {self.tipo}, "
                f"tempo: {self.durata}")