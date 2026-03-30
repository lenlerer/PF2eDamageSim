def textSanitize(damage_type: str) -> str:
    #sanitize the dmg type by setting lwoer case and replacing whitespace with _
    return damage_type.lower().replace(" ", "_")