from abc import ABC, abstractmethod
from typing import Tuple

# =====================================================================
# 1. ABSTRACTION
# =====================================================================
# We define an abstract base class 'Ingredient' using Python's 'abc' module.
# An abstract class cannot be instantiated directly. It acts as a blueprint, 
# defining what attributes and methods all ingredients must have, but hides 
# the internal complexity of how different ingredients behave.

class Ingredient(ABC):
    """
    Abstract Base Class representing a generic potion ingredient.
    Demonstrates: Abstraction & Encapsulation.
    """
    
    def __init__(self, name: str, potency: float, toxicity: float):
        self._name = name
        # Using setter methods to initialize attributes (demonstrates encapsulation)
        self.potency = potency
        self.toxicity = toxicity

    # =====================================================================
    # 2. ENCAPSULATION
    # =====================================================================
    # Encapsulation is the bundling of data (attributes) and methods that operate 
    # on that data into a single unit (class), and restricting direct access to 
    # some of the object's components.
    # In Python, we use prefixing underscores to suggest privacy and use '@property' 
    # to control how variables are read and modified, enforcing data validation rules.

    @property
    def name(self) -> str:
        """Getter for the name of the ingredient (Read-only)."""
        return self._name

    @property
    def potency(self) -> float:
        """Getter for potency."""
        return self.__potency

    @potency.setter
    def potency(self, value: float):
        """
        Setter for potency with validation constraints.
        Ensures potency is always a decimal float between 0.0 and 1.0.
        """
        if not (0.0 <= value <= 1.0):
            raise ValueError(f"Potency for '{self.name}' must be between 0.0 and 1.0. Got: {value}")
        self.__potency = round(value, 2)

    @property
    def toxicity(self) -> float:
        """Getter for toxicity."""
        return self.__toxicity

    @toxicity.setter
    def toxicity(self, value: float):
        """
        Setter for toxicity with validation constraints.
        Ensures toxicity is always a decimal float between 0.0 and 1.0.
        """
        if not (0.0 <= value <= 1.0):
            raise ValueError(f"Toxicity for '{self.name}' must be between 0.0 and 1.0. Got: {value}")
        self.__toxicity = round(value, 2)

    # --- Abstract Methods ---
    # Concrete subclasses MUST implement these methods, otherwise they cannot be instantiated.
    
    @abstractmethod
    def react_to_heat(self, temperature: float) -> Tuple[float, float]:
        """
        Calculates the change in potency and toxicity based on the brewing temperature.
        Must return a tuple: (potency_modifier, toxicity_modifier)
        """
        pass

    @abstractmethod
    def get_category(self) -> str:
        """Returns the category description of the ingredient type."""
        pass

    def __str__(self) -> str:
        """Utility method to print ingredient details."""
        return f"[{self.get_category()}] {self.name} (Potency: {self.potency}, Toxicity: {self.toxicity})"
