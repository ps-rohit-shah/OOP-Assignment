from typing import Tuple
from .base import Ingredient

# =====================================================================
# 3. INHERITANCE
# =====================================================================
# Inheritance allows a class (subclass) to inherit attributes and methods 
# from another class (superclass). This promotes code reuse and hierarchical 
# organization. Here, 'Herb', 'Mineral', and 'MagicalEssence' all inherit 
# from the 'Ingredient' class.

class Herb(Ingredient):
    """
    Herb subclass of Ingredient. Represents botanical items.
    Demonstrates: Inheritance & Polymorphism (specialized heat reaction).
    """
    
    def get_category(self) -> str:
        return "Botanical Herb"

    # =====================================================================
    # 4. POLYMORPHISM
    # =====================================================================
    # Polymorphism means "many forms". It allows different subclasses of a common 
    # superclass to implement methods with the same name but different behaviors.
    # When react_to_heat() is called, each ingredient type responds uniquely.
    
    def react_to_heat(self, temperature: float) -> Tuple[float, float]:
        """
        Herbs prefer gentle, low temperatures.
        - Under low/moderate heat (under 60°C): potency increases slightly (+0.15).
        - Under extreme heat (60°C and above): they burn, reducing potency (-0.30) 
          and releasing acrid toxins (+0.20).
        """
        if temperature < 60.0:
            return 0.15, 0.0
        else:
            return -0.30, 0.20


class Mineral(Ingredient):
    """
    Mineral subclass of Ingredient. Represents crystalline or metallic items.
    Demonstrates: Inheritance & Polymorphism (specialized heat reaction).
    """

    def get_category(self) -> str:
        return "Geological Mineral"

    def react_to_heat(self, temperature: float) -> Tuple[float, float]:
        """
        Minerals require intense heat to dissolve and activate.
        - Under low heat (under 80°C): they remain insoluble, reducing potency (-0.10).
        - Under high heat (80°C and above): they dissolve, boosting potency (+0.30) 
          and neutralizing some impurities (-0.10).
        """
        if temperature < 80.0:
            return -0.10, 0.0
        else:
            return 0.30, -0.10


class MagicalEssence(Ingredient):
    """
    MagicalEssence subclass of Ingredient. Represents volatile magical fluids.
    Demonstrates: Inheritance & Polymorphism (specialized heat reaction).
    """

    def get_category(self) -> str:
        return "Magical Essence"

    def react_to_heat(self, temperature: float) -> Tuple[float, float]:
        """
        Magical essences are highly unstable and react drastically to heat.
        - Under moderate heat (under 120°C): energy expands, doubling potency modifier (+0.25).
        - Under extreme heat (120°C and above): they threaten to explode, causing a 
          massive spike in toxicity (+0.50) and a drop in potency (-0.20).
        """
        if temperature < 120.0:
            return 0.25, 0.0
        else:
            return -0.20, 0.50
