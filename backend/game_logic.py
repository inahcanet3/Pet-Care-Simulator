from backend.actions import get_action_history, perform_action


class GameLogic:
    def __init__(self, pet):
        self.pet = pet

    def do_action(self, action_name):
        return perform_action(self.pet.pet_id, action_name)

    def get_pet_stats(self):
        return self.pet.get_stats()

    def get_action_history(self):
        return get_action_history(self.pet.pet_id)
