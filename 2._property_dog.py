# @property - Vet Dog Registration
# Main idea: Use a method like an attribute, but with a check

# MAIN: Approved list - our checklist
APPROVED_BREEDS = ["Mastiff", "Chihuahua", "Corgi", "Shar Pei", "Beagle", "French Bulldog", "Pug", "Pointer"]

class Dog:
    def __init__(self, name='Fido', breed='Mastiff'):
        self.name = name   # MAIN: This runs through the setter, not straight to storage
        self.breed = breed # MAIN: Same here - it gets checked first

    # --- NAME ---
    # GETTER: When you do dog.name, this runs. No brackets needed.
    @property
    def name(self):
        return self._name  # _name is the real hidden storage

    # SETTER: When you do dog.name = "Bella", this runs. This is the guard.
    @name.setter
    def name(self, name):
        # MAIN CHECK: Must be string, 1 to 25 chars
        if isinstance(name, str) and 1 <= len(name) <= 25:
            self._name = name
        else:
            raise ValueError("Name must be a string between 1 and 25 characters.")

    # --- BREED ---
    # GETTER: When you do dog.breed, this runs
    @property
    def breed(self):
        return self._breed

    # SETTER: When you do dog.breed = "Pug", this runs
    @breed.setter
    def breed(self, breed):
        # MAIN CHECK: Must be in APPROVED_BREEDS list
        if breed in APPROVED_BREEDS:
            self._breed = breed
        else:
            raise ValueError("Breed must be in the list of approved breeds.")

# TEST: This works
dog1 = Dog("Buddy", "Corgi")
print(dog1.name, dog1.breed)

# TEST: Try this live - this will FAIL (blocked by setter)
# dog1.breed = "Dragon"