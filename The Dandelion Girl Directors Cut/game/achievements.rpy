init python:

    achievement.register("OPENING_COMPLETE")
    achievement.register("DAY_1_COMPLETE")
    achievement.register("DAY_2_COMPLETE")
    achievement.register("JULIE_FAREWELL")
    achievement.register("ANNE_SECRET")
    achievement.register("GAME_COMPLETE")


    def unlock_achievement(achievement_id):

        if not achievement.has(achievement_id):

            achievement.grant(achievement_id)
            achievement.sync()
