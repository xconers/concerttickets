# === Stage 23: Взвешенный рейтинг ===
# Project: ConcertTickets
from dataclasses import dataclass


@dataclass
class TicketRating:
    artistic_merit: float
    venue_quality: float
    date_convenience: float
    price_value: float
    demand_popularity: float
    weights: dict = None

    def __post_init__(self):
        if self.weights is None:
            self.weights = {"artistic_merit": 0.25, "venue_quality": 0.20,
                            "date_convenience": 0.20, "price_value": 0.20,
                            "demand_popularity": 0.15}
        total = sum(self.weights.values())
        if total <= 0:
            raise ValueError("Weights must sum to a positive number.")
        self.weights = {k: v / total for k, v in self.weights.items()}

    def weight(self, indicator):
        if indicator not in self.weights:
            raise KeyError(f"Unknown indicator: {indicator}")
        return self.weights[indicator]

    def weighted_score(self):
        total = sum(self.weight(indicator) * value
                    for indicator, value in
                    (("artistic_merit", self.artistic_merit),
                     ("venue_quality", self.venue_quality),
                     ("date_convenience", self.date_convenience),
                     ("price_value", self.price_value),
                     ("demand_popularity", self.demand_popularity)))
        return total

    def rank(self, others):
        scored = []
        for candidate in others:
            score = self.weighted_score(candidate)
            scored.append((score, candidate))
        scored.sort(key=lambda pair: pair[0], reverse=True)
        return scored
