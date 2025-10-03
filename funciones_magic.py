
def get_deck_size(): 
    """Prompt the user for the deck size and return it as an integer.

    This function asks the user to enter the number of cards in their deck.
    Since input() always returns a string, the value is converted to an integer
    before being returned.

    :return: int - the number of cards entered by the user.
    """
    your_deck=input("Enter your deck size: ")
    return int(your_deck)

def count_deck(your_deck): 
    """Validate if a deck size is legal in Magic: The Gathering.

    :param your_deck: int - number of cards in the deck.
    :return: bool - True if the deck has 60 or more cards, False otherwise.

    According to MTG rules, a deck must contain at least 60 cards.
    """
    if your_deck<60: 
        return False
    elif your_deck>=60:
        return True

#land_ratio This function will determine the number of lands the user's Magic deck has.

def land_ratio(your_deck,total_lands):
    """Calculate the percentage of land cards in a deck.

    :param your_deck: int - total number of cards in the deck.
    :param total_lands: int - number of land cards in the deck.
    :return: float - percentage of land cards in the deck.

    The function divides the number of land cards by the total number of cards
    and multiplies by 100 to calculate the percentage of lands.
    It returns the raw float value, leaving formatting (rounding/decimals)
    to be handled in the summary function.
    """
    percentage_land=(total_lands/your_deck)*100
    return percentage_land

def creature_ratio(your_deck,total_creature):
    """Calculate the percentage of creature cards in a deck.

    :param your_deck: int - total number of cards in the deck.
    :param total_creature: int - number of creature cards in the deck.
    :return: float - percentage of creatures in the deck.

    The function divides the number of creature cards by the total number of cards
    and multiplies by 100 to calculate the percentage of creatures.
    """
    percentage_creature=(total_creature/your_deck)*100
    return percentage_creature

def spell_ratio(your_deck,total_spell): 
    """Calculate the percentage of spell cards in a deck.

    :param your_deck: int - total number of cards in the deck.
    :param total_spell: int - number of spell cards in the deck.
    :return: float - percentage of spells in the deck.

    The function divides the number of spell cards by the total number of cards
    and multiplies by 100 to calculate the percentage of spells.
    """
    percentage_spell=(total_spell/your_deck)*100
    return percentage_spell

def instant_ratio(total_spell,total_instant):
    """Calculate the percentage of instants within the spell category.

    :param total_spell: int - total number of spell cards in the deck.
    :param total_instant: int - number of instant cards (a subcategory of spells).
    :return: float - percentage of instants within the spell category.

    The function divides the number of instant cards by the total number of spells
    and multiplies by 100 to calculate the percentage of instants.
    If total_spell is 0, the ratio is not applicable.
    """
    percentage_instant=(total_instant/total_spell)*100
    return percentage_instant

def mana_ratio(total_lands,your_deck): 
    """Evaluate the land ratio in a Magic: The Gathering deck.

    :param total_lands: int - number of land cards in the deck.
    :param your_deck: int - total number of cards in the deck.
    :return: str - one of three states: "LOW", "OK", or "HIGH".

    The function calculates the percentage of land cards by dividing 
    the number of lands by the total deck size. Based on the result:
    - Returns "LOW" if lands are less than 35% of the deck.
    - Returns "OK" if lands are between 35% and 45% of the deck.
    - Returns "HIGH" if lands are more than 45% of the deck.

    This provides a simple heuristic to check if the deck's mana base 
    is balanced, without analyzing individual mana costs (CMC).
    """
    lands_pct=total_lands/your_deck
    if lands_pct < 0.35:
        return "LOW"
    elif lands_pct <= 0.45:
        return "OK"
    else: 
        return "HIGH"

def validate_deck(your_deck, total_lands, total_creature, total_spell, total_instant):
    """Validate the integrity of a Magic: The Gathering deck configuration.

    This function checks whether a deck follows basic structural rules:
    - A deck must contain at least 60 cards.
    - No category (lands, creatures, spells, instants) can have negative values.
    - Lands, creatures, or spells cannot exceed the total deck size.
    - The sum of lands, creatures, and spells must exactly equal the total deck size.
    - Instants cannot exceed the number of spells (since instants are a subcategory).
    - Decks cannot contain 0 lands (heuristic: base mana must exist).

    :param your_deck: int - total number of cards in the deck.
    :param total_lands: int - number of land cards.
    :param total_creature: int - number of creature cards.
    :param total_spell: int - number of spell cards (instants + sorceries + others).
    :param total_instant: int - number of instant cards (subcategory of spells).
    :return: tuple - (bool, str or None)
        * (False, "error message") if any validation fails.
        * (True, None) if the deck is valid.
    """
    if your_deck < 60:
        return False, "Error: Your deck cannot contain fewer than 60 cards."
    if total_lands < 0 or total_creature < 0 or total_spell < 0 or total_instant < 0:
        return False, "Error: Negative card counts are not allowed."
    if total_lands > your_deck or total_creature > your_deck or total_spell > your_deck:
        return False, "Error: A category exceeds the total number of cards in the deck."
    if total_lands + total_creature + total_spell != your_deck:
        return False, "Error: The sum does not match the total."
    if total_instant > total_spell:
        return False, "Error: Instants cannot exceed spells."
    if total_lands <= 0:
        return False, "Error: Deck cannot have 0 lands."
    return True, None 

def deck_summary(your_deck,total_lands,total_creature,total_spell,total_instant): 
    is_valid,msg_err=validate_deck(your_deck,total_lands,total_creature,total_spell,total_instant)
    if not is_valid: 
        return msg_err
    
    pct_lands=land_ratio(your_deck,total_lands)
    pct_creatures=creature_ratio(your_deck,total_creature)
    pct_spells=spell_ratio(your_deck,total_spell)
    
    if total_spell>0: 
        pct_instant_of_spells=instant_ratio(total_spell,total_instant)
    else: 
        pct_instant_of_spells="N/A"
        
    mana_state=mana_ratio(total_lands,your_deck)
    if mana_state == "LOW":
        mana_msg="Low lands: Consider upgrading your mana base."
    elif mana_state == "OK":
        mana_msg="Balanced: Reasonable mana base."
    else: 
        mana_msg="Too many lands: you could go down a bit to draw more spells."

    lands_txt=f"{pct_lands:.1f}%"
    creatures_txt=f"{pct_creatures:.1f}%"
    spells_txt=f"{pct_spells:.1f}%"
    if pct_instant_of_spells=="N/A":
        instants_txt="N/A"
    else:
        instants_txt=f"{pct_instant_of_spells:.1f}%"
    
    summary = (
    f"=== Deck Summary ===\n"
    f"Total de cartas: {your_deck}\n"
    f"Lands     : {lands_txt}  ({total_lands})\n"
    f"Creatures : {creatures_txt}  ({total_creature})\n"
    f"Spells    : {spells_txt}  ({total_spell})\n"
    f"Instants (of spells): {instants_txt}  ({total_instant})\n\n"
    f"Recomendación de base de maná: {mana_msg}"
    )
    return summary

def prompt_int(msg: str) -> int:

    while True:
        s = input(msg).strip()
        try:
            return int(s)
        except ValueError:
            print("Por favor ingresá un número entero (sin comas ni puntos).")

if __name__ == "__main__":

    your_deck     = prompt_int("Total de cartas del mazo: ")
    total_lands   = prompt_int("Cantidad de TIERRAS: ")
    total_creature= prompt_int("Cantidad de CRIATURAS: ")
    total_spell   = prompt_int("Cantidad de HECHIZOS (spells): ")
    total_instant = prompt_int("Cantidad de INSTANTÁNEOS: ")


    ok, err = validate_deck(your_deck, total_lands, total_creature, total_spell, total_instant)
    if not ok:
        print(err)
    else:
        # 3) Mostrar el resumen final
        print(deck_summary(your_deck, total_lands, total_creature, total_spell, total_instant))