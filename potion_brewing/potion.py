# =====================================================================
# POTION CLASS (Supporting Encapsulation & Domain Logic)
# =====================================================================
class Potion:
    """
    Represents the final brewed product.
    Demonstrates: Encapsulation (Read-only data once brewed).
    """
    def __init__(self, name: str, potency: float, toxicity: float):
        # Once a potion is brewed, its properties are fixed. We expose them
        # as read-only properties without setter methods to prevent modification.
        self._name = name
        self._potency = min(max(potency, 0.0), 1.0)
        self._toxicity = min(max(toxicity, 0.0), 1.0)

    @property
    def name(self) -> str:
        return self._name

    @property
    def potency(self) -> float:
        return round(self._potency, 2)

    @property
    def toxicity(self) -> float:
        return round(self._toxicity, 2)

    def evaluate_quality(self) -> str:
        """Determine potion grade based on potency and toxicity safety."""
        if self.toxicity > 0.6:
            return "[FAIL] Hazardous Sludge (Toxicity is too high!)"
        elif self.potency >= 0.8:
            return "[GOLD] Legendary Elixir (Superb quality)"
        elif self.potency >= 0.5:
            return "[GOOD] Standard Potent Potion (Good quality)"
        else:
            return "[POOR] Diluted Mixture (Low quality)"

    def __str__(self) -> str:
        return (f"--- Potion: {self.name} ---\n"
                f" * Potency Level:  {self.potency}/1.0\n"
                f" * Toxicity Level: {self.toxicity}/1.0\n"
                f" * Safety Grade:   {self.evaluate_quality()}\n"
                f"----------------------------")
