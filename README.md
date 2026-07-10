# 🧙 Fantasy Potion Brewing Simulator

A lightweight, educational Python package designed to demonstrate the four core pillars of Object-Oriented Programming (OOP): **Abstraction**, **Encapsulation**, **Inheritance**, and **Polymorphism**. 

Instead of using standard, dry real-world examples (like `Car` or `Employee`), this project models a magical fantasy cauldron where botanical herbs, geological minerals, and volatile essences react differently to heat levels.

---

## 📂 Project Structure

```text
├── potion_brewing/            # Core package directory
│   ├── __init__.py            # Exposes public classes for clean importing
│   ├── base.py                # Contains Abstract Base Class 'Ingredient'
│   ├── ingredients.py         # Subclasses 'Herb', 'Mineral', and 'MagicalEssence'
│   ├── potion.py              # Potion representation
│   └── cauldron.py            # Brewing engine coordinating simulation
└── main.py                    # Demonstration runner script
```

---

## 🛠️ OOP Concepts Illustrated

### 1. Abstraction (Hiding Complexity)
* **What is it?** Providing a simple interface to the user while hiding internal implementation details.
* **Where to find it?** [base.py](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/base.py)
* **Code Reference**:
  - The [Ingredient](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/base.py#L12) class is an abstract base class (inheriting from `abc.ABC`).
  - It declares `@abstractmethod` placeholders like `react_to_heat(temperature)` and `get_category()`.
  - It prevents instantiation of the raw class directly:
    ```python
    # This will raise a TypeError:
    ingredient = Ingredient("Mystery Powder", 0.5, 0.1)
    ```

### 2. Encapsulation (Protecting State and Data Validation)
* **What is it?** Grouping variables and methods into a single class unit, and preventing raw, direct access or manipulation of inner attributes.
* **Where to find it?** 
  - [base.py](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/base.py): Properties for `potency` and `toxicity` enforce validation rules between `0.0` and `1.0`.
  - [potion.py](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/potion.py): The [Potion](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/potion.py#L4) attributes are exposed as getters only, making potion metrics immutable after brewing.
  - [cauldron.py](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/cauldron.py): The ingredient storage array is strictly private (`self.__ingredients`) to protect cauldron contents from direct external alteration.

### 3. Inheritance (Code Reuse)
* **What is it?** Creating hierarchical structures where child classes inherit state and operations from parent classes.
* **Where to find it?** [ingredients.py](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/ingredients.py)
* **Code Reference**:
  - [Herb](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/ingredients.py#L11), [Mineral](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/ingredients.py#L38), and [MagicalEssence](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/ingredients.py#L60) inherit directly from the `Ingredient` superclass:
    ```python
    class Herb(Ingredient):
        # Automatically gains name, potency, toxicity, validation setters, and __str__
    ```

### 4. Polymorphism (Custom Subclass Behaviors)
* **What is it?** Allowing different child classes to execute specialized code through a uniform interface.
* **Where to find it?** [ingredients.py](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/ingredients.py) and [cauldron.py](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/cauldron.py)
* **Code Reference**:
  - Each subclass overrides the `react_to_heat(temperature)` method differently:
    - **Herb**: Flourishes at gentle temperatures; burns under high heat.
    - **Mineral**: Requires high temperatures to dissolve and activate.
    - **MagicalEssence**: Reacts volatilely, spiking in toxicity if overheated.
  - Inside [cauldron.py](file:///c:/Users/RohitNShah/Desktop/OOPS%20project/potion_brewing/cauldron.py), the `brew()` method iterates through a list of ingredients and polymorphically triggers `react_to_heat()`, trusting each object to handle its own behavior.

---

## 🚀 Running the Project

You do not need to install any external dependencies since the project only uses built-in Python modules.

Simply run the entrypoint script:
```powershell
python main.py
```

### Example Simulation Output

```text
--- [4] Brewing Simulation (Polymorphism in Cauldron) ---
Added to cauldron: [Botanical Herb] Sunbloom Flower (Potency: 0.6, Toxicity: 0.1)
Added to cauldron: [Geological Mineral] Iron Pyrite (Potency: 0.4, Toxicity: 0.2)
Added to cauldron: [Magical Essence] Phoenix Tear (Potency: 0.7, Toxicity: 0.3)

[Brewing] Brewing 'Volcanic Healing Draught' at 100.0 degrees C...
 > Sunbloom Flower reacted: Potency 0.6 -> 0.30, Toxicity 0.1 -> 0.30
 > Iron Pyrite reacted: Potency 0.4 -> 0.70, Toxicity 0.2 -> 0.10
 > Phoenix Tear reacted: Potency 0.7 -> 0.95, Toxicity 0.3 -> 0.30
--- Potion: Volcanic Healing Draught ---
 * Potency Level:  0.65/1.0
 * Toxicity Level: 0.23/1.0
 * Safety Grade:   [GOOD] Standard Potent Potion (Good quality)
