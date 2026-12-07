from database.database import get_connection


class Pet:
    ANIMALS = ["Bird", "Cat", "Dog", "Bunny", "Pig"]

    def __init__(self, pet_id, pet_name, animal_type):
        self.pet_id = pet_id
        self.pet_name = pet_name
        self.animal_type = animal_type

    @staticmethod
    def adopt_pet(pet_name, animal_type):
        if animal_type not in Pet.ANIMALS:
            raise ValueError("Invalid animal type.")
        if not pet_name.strip():
            raise ValueError("Please enter a pet name.")

        with get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO pets (pet_name, animal_type) VALUES (?, ?)",
                (pet_name.strip(), animal_type),
            )
            pet_id = cursor.lastrowid
            cursor.execute(
                "INSERT INTO pet_stats (pet_id, happiness, wellness, energy, hunger) "
                "VALUES (?, 100, 100, 100, 0)",
                (pet_id,),
            )

        print(f"You adopted {pet_name.strip()} the {animal_type}!")
        return Pet(pet_id, pet_name.strip(), animal_type)

    def get_stats(self):
        with get_connection() as connection:
            result = connection.execute(
                "SELECT happiness, wellness, energy, hunger FROM pet_stats WHERE pet_id = ?",
                (self.pet_id,),
            ).fetchone()

        if result is None:
            return None
        return dict(zip(["happiness", "wellness", "energy", "hunger"], result))
