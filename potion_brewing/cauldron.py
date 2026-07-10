from typing import List
from .base import Ingredient
from .potion import Potion

# =====================================================================
# CAULDRON CLASS (Demonstrating Polymorphism in Action)
# =====================================================================
class Cauldron:
    """
    Manages the collection of ingredients and coordinates the brewing process.
    Demonstrates: Encapsulation (private storage) and Polymorphism.
    """
    def __init__(self):
        # Private list of ingredients inside the cauldron
        self.__ingredients: List[Ingredient] = []

    def add_ingredient(self, ingredient: Ingredient):
        """
        Adds an ingredient to the cauldron.
        This illustrates polymorphic parameter handling: we can pass any object 
        that is a subclass of the abstract class 'Ingredient'.
        """
        if not isinstance(ingredient, Ingredient):
            raise TypeError("Only valid potion Ingredients can be added to the cauldron!")
        self.__ingredients.append(ingredient)
        print(f"Added to cauldron: {ingredient}")

    def brew(self, potion_name: str, temperature: float) -> Potion:
        """
        Brews the added ingredients at a specific temperature.
        This demonstrates Polymorphism in action: we loop through the ingredients list 
        and call `react_to_heat(temperature)` on each. The cauldron does not need to 
        know whether the ingredient is a Herb, Mineral, or MagicalEssence. It trusts 
        each object to execute its own unique heat reaction logic.
        """
        if not self.__ingredients:
            raise ValueError("Cannot brew an empty cauldron! Add some ingredients first.")

        print(f"\n[Brewing] Brewing '{potion_name}' at {temperature} degrees C...")
        
        total_potency = 0.0
        total_toxicity = 0.0

        for ingredient in self.__ingredients:
            # Polymorphic method execution:
            potency_mod, toxicity_mod = ingredient.react_to_heat(temperature)
            
            # Apply modifications safely using encapsulated property getters/setters
            original_potency = ingredient.potency
            original_toxicity = ingredient.toxicity
            
            # Calculate new local values (bounded between 0.0 and 1.0)
            new_potency = min(max(original_potency + potency_mod, 0.0), 1.0)
            new_toxicity = min(max(original_toxicity + toxicity_mod, 0.0), 1.0)
            
            print(f" > {ingredient.name} reacted: Potency {original_potency} -> {new_potency:.2f}, "
                  f"Toxicity {original_toxicity} -> {new_toxicity:.2f}")
            
            total_potency += new_potency
            total_toxicity += new_toxicity

        # Compute averages for the final potion
        avg_potency = total_potency / len(self.__ingredients)
        avg_toxicity = total_toxicity / len(self.__ingredients)

        # Clear the cauldron for the next brew
        self.__ingredients.clear()

        return Potion(potion_name, avg_potency, avg_toxicity)
