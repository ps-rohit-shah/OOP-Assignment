from potion_brewing import Ingredient, Herb, Mineral, MagicalEssence, Cauldron

if __name__ == "__main__":
    print("==================================================================")
    print("      Welcome to the OOP Fantasy Potion Brewing Simulator         ")
    print("==================================================================")
    print("This simulation highlights the 4 major Object-Oriented programming concepts:\n"
          "1. Abstraction (Ingredient abstract class)\n"
          "2. Inheritance (Herb, Mineral, MagicalEssence subclasses)\n"
          "3. Encapsulation (Private fields with getter/setter validations)\n"
          "4. Polymorphism (Custom behaviors for react_to_heat() & Cauldron brewing)\n")

    # --- CONCEPT 1: Abstraction Demonstration ---
    print("--- [1] Testing Abstraction ---")
    try:
        # Trying to instantiate the abstract class directly (will fail)
        print("Attempting to instantiate the abstract 'Ingredient' class...")
        failed_ingredient = Ingredient("Mystery Powder", 0.5, 0.1) # type: ignore
    except TypeError as e:
        print(f"Success! Cannot instantiate abstract class: {e}\n")

    # --- CONCEPT 2 & 3: Inheritance & Encapsulation Demonstration ---
    print("--- [2 & 3] Testing Inheritance & Encapsulation ---")
    # Let's instantiate concrete subclasses
    sunbloom_herb = Herb("Sunbloom Flower", potency=0.6, toxicity=0.1)
    ironore_mineral = Mineral("Iron Pyrite", potency=0.4, toxicity=0.2)
    phoenix_essence = MagicalEssence("Phoenix Tear", potency=0.7, toxicity=0.3)

    print(f"Created: {sunbloom_herb}")
    print(f"Created: {ironore_mineral}")
    print(f"Created: {phoenix_essence}\n")

    # Testing encapsulation boundaries (should trigger validation error)
    print("Testing encapsulation constraints (setting negative potency)...")
    try:
        sunbloom_herb.potency = -0.5
    except ValueError as e:
        print(f"Success! Encapsulation prevented invalid potency value: {e}\n")

    # --- CONCEPT 4: Polymorphism Demonstration ---
    print("--- [4] Brewing Simulation (Polymorphism in Cauldron) ---")
    
    # Simulation 1: High Temperature Brewing (100 degrees C)
    # At 100 degrees C: 
    # - Herbs will burn (potency drops, toxicity goes up)
    # - Minerals will dissolve well (potency goes up, toxicity goes down)
    # - Magical Essences will remain stable (limit is 120 degrees C)
    cauldron_1 = Cauldron()
    cauldron_1.add_ingredient(Herb("Sunbloom Flower", potency=0.6, toxicity=0.1))
    cauldron_1.add_ingredient(Mineral("Iron Pyrite", potency=0.4, toxicity=0.2))
    cauldron_1.add_ingredient(MagicalEssence("Phoenix Tear", potency=0.7, toxicity=0.3))
    
    high_temp_potion = cauldron_1.brew("Volcanic Healing Draught", temperature=100.0)
    print(high_temp_potion)
    print()

    # Simulation 2: Gentle Temperature Brewing (50 degrees C)
    # At 50 degrees C:
    # - Herbs will thrive (potency goes up)
    # - Minerals won't dissolve (potency goes down)
    # - Magical Essences will remain stable (potency goes up)
    cauldron_2 = Cauldron()
    cauldron_2.add_ingredient(Herb("Sunbloom Flower", potency=0.6, toxicity=0.1))
    cauldron_2.add_ingredient(Mineral("Iron Pyrite", potency=0.4, toxicity=0.2))
    cauldron_2.add_ingredient(MagicalEssence("Phoenix Tear", potency=0.7, toxicity=0.3))

    gentle_potion = cauldron_2.brew("Gentle Rejuvenation Tonic", temperature=50.0)
    print(gentle_potion)
    print()

    # Simulation 3: Dangerous Overheat (150 degrees C)
    # At 150 degrees C:
    # - Magical Essences will trigger a toxicity spike
    # - Herbs will burn severely
    # - Minerals will dissolve perfectly
    cauldron_3 = Cauldron()
    cauldron_3.add_ingredient(Herb("Sunbloom Flower", potency=0.6, toxicity=0.1))
    cauldron_3.add_ingredient(Mineral("Iron Pyrite", potency=0.4, toxicity=0.2))
    cauldron_3.add_ingredient(MagicalEssence("Phoenix Tear", potency=0.7, toxicity=0.3))

    overheated_potion = cauldron_3.brew("Unstable Fire Elixir", temperature=150.0)
    print(overheated_potion)
    print()

    print("==================================================================")
    print("                   Simulation Finished Successfully!             ")
    print("==================================================================")
