from database.database import get_connection

ACTION_EFFECTS = {
    "Feed": {"happiness": 0, "wellness": 5, "energy": 0, "hunger": -30},
    "Play": {"happiness": 15, "wellness": 0, "energy": -15, "hunger": 10},
    "Clean": {"happiness": 5, "wellness": 15, "energy": 0, "hunger": 0},
    "Sleep": {"happiness": 0, "wellness": 5, "energy": 30, "hunger": 5},
    "Pet": {"happiness": 10, "wellness": 0, "energy": 0, "hunger": 0},
}


def perform_action(pet_id, action_name):
    if action_name not in ACTION_EFFECTS:
        raise ValueError("Invalid action.")

    with get_connection() as connection:
        cursor = connection.cursor()
        current_stats = cursor.execute(
            "SELECT happiness, wellness, energy, hunger FROM pet_stats WHERE pet_id = ?",
            (pet_id,),
        ).fetchone()
        if current_stats is None:
            raise ValueError("Pet not found.")

        stat_names = ["happiness", "wellness", "energy", "hunger"]
        changes = ACTION_EFFECTS[action_name]
        new_stats = {
            stat: max(0, min(100, current_stats[index] + changes[stat]))
            for index, stat in enumerate(stat_names)
        }

        cursor.execute(
            "UPDATE pet_stats SET happiness=?, wellness=?, energy=?, hunger=? WHERE pet_id=?",
            (new_stats["happiness"], new_stats["wellness"], new_stats["energy"],
             new_stats["hunger"], pet_id),
        )
        action_result = cursor.execute(
            "SELECT action_id FROM action_types WHERE action_name = ?", (action_name,)
        ).fetchone()
        if action_result is None:
            raise ValueError("Action type not found in database.")

        actual_changes = [new_stats[s] - current_stats[i] for i, s in enumerate(stat_names)]
        cursor.execute(
            """INSERT INTO action_history
               (pet_id, action_id, happiness_change, wellness_change, energy_change, hunger_change)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (pet_id, action_result[0], *actual_changes),
        )
    return new_stats


def get_action_history(pet_id):
    with get_connection() as connection:
        rows = connection.execute(
            """SELECT action_types.action_name, action_history.timestamp,
                      happiness_change, wellness_change, energy_change, hunger_change
               FROM action_history
               JOIN action_types ON action_types.action_id = action_history.action_id
               WHERE action_history.pet_id = ?
               ORDER BY action_history.action_log_id DESC LIMIT 30""",
            (pet_id,),
        ).fetchall()
    return rows
