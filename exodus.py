#!/usr/bin/env python3
"""
EXODUS: Space Colony Survival
A persistent space colony management game.
"""

import json
import os
import random
import time
import sys

SAVE_DIR = os.path.expanduser("~/Testingonetwothree")
SAVE_FILE = os.path.join(SAVE_DIR, "exodus_save.json")
SAVE_VERSION = 1

# ============================================================
# GAME DATA
# ============================================================

BUILDINGS = {
    "solar_panel": {
        "name": "Solar Panel Array",
        "cost": {"materials": 20},
        "production": {"power": 5},
        "consumption": {},
        "description": "Generates power from sunlight.",
    },
    "habitat": {
        "name": "Habitat Module",
        "cost": {"materials": 40, "power": 2},
        "production": {},
        "consumption": {"power": 2},
        "capacity": 10,
        "description": "Houses up to 10 colonists.",
    },
    "farm": {
        "name": "Hydroponic Farm",
        "cost": {"materials": 30},
        "production": {"food": 8},
        "consumption": {"power": 3, "water": 2},
        "description": "Grows food using hydroponics.",
    },
    "water_extractor": {
        "name": "Ice Water Extractor",
        "cost": {"materials": 25},
        "production": {"water": 6},
        "consumption": {"power": 2},
        "description": "Extracts water from subsurface ice.",
    },
    "mine": {
        "name": "Surface Mine",
        "cost": {"materials": 35},
        "production": {"materials": 4},
        "consumption": {"power": 3},
        "description": "Mines raw materials from the surface.",
    },
    "trading_post": {
        "name": "Trading Post",
        "cost": {"materials": 50},
        "production": {"credits": 3},
        "consumption": {"power": 2},
        "description": "Generates credits from trade with Earth.",
    },
}

EVENTS = [
    {
        "name": "Dust Storm",
        "description": "A massive dust storm reduces solar output!",
        "effect": {"power": -10},
        "chance": 0.08,
    },
    {
        "name": "Meteor Shower",
        "description": "A meteor shower damages structures!",
        "effect": {"materials": -15},
        "chance": 0.05,
    },
    {
        "name": "Ice Deposit Found",
        "description": "Surveyors discovered a rich ice deposit!",
        "effect": {"water": 20},
        "chance": 0.07,
    },
    {
        "name": "Supply Drop from Earth",
        "description": "Earth sent emergency supplies!",
        "effect": {"materials": 25, "food": 15},
        "chance": 0.06,
    },
    {
        "name": "Solar Flare",
        "description": "A solar flare temporarily boosts panel output!",
        "effect": {"power": 15},
        "chance": 0.05,
    },
    {
        "name": "Equipment Malfunction",
        "description": "A critical system malfunctioned.",
        "effect": {"materials": -10, "power": -5},
        "chance": 0.07,
    },
    {
        "name": "Colonist Ingenuity",
        "description": "Colonists found a way to improve food production!",
        "effect": {"food": 12},
        "chance": 0.06,
    },
    {
        "name": "Earth News: Crisis Worsens",
        "description": "Reports from Earth grow more dire. More refugees incoming.",
        "effect": {},
        "population_change": 3,
        "chance": 0.08,
    },
    {
        "name": "Mineral Vein Discovered",
        "description": "Miners struck a rich mineral vein!",
        "effect": {"materials": 30},
        "chance": 0.05,
    },
    {
        "name": "Water Contamination",
        "description": "A water tank was contaminated. Supplies lost.",
        "effect": {"water": -12},
        "chance": 0.06,
    },
]

EARTH_UPDATES = [
    "Earth's global temperature has risen another 0.3°C. Coastal cities are flooding.",
    "Political tensions over space program funding escalate worldwide.",
    "A new wave of climate refugees overwhelms European borders.",
    "Earth's last major coral reef system has been declared dead.",
    "The United Nations ratifies the Exodus Protocol — Mars colonization is humanity's priority.",
    "Food shortages reported across South Asia. Rationing begins.",
    "A massive wildfire season devastates North America.",
    "Earth's magnetic field shows signs of weakening. Scientists concerned.",
    "The first orbital evacuation shuttle is under construction.",
    "Global birth rates plummet as hope fades on Earth.",
    "Underground bunker cities proposed as stopgap measure on Earth.",
    "Antarctic ice sheet collapse accelerates beyond projections.",
]

# ============================================================
# SAVE/LOAD
# ============================================================

def new_game():
    """Create a new game state."""
    return {
        "save_version": SAVE_VERSION,
        "colony_name": "",
        "sol": 1,
        "population": 10,
        "morale": 75,
        "resources": {
            "power": 20,
            "food": 50,
            "water": 40,
            "materials": 80,
            "credits": 10,
        },
        "buildings": {
            "solar_panel": 2,
            "habitat": 1,
            "farm": 1,
            "water_extractor": 1,
            "mine": 0,
            "trading_post": 0,
        },
        "history": [],
        "earth_update_index": 0,
        "stats": {
            "buildings_built": 0,
            "colonists_lost": 0,
            "events_survived": 0,
            "peak_population": 10,
        },
    }


def save_game(state):
    """Save game state to file."""
    with open(SAVE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def load_game():
    """Load game state from file."""
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            state = json.load(f)
        state = migrate_save(state)
        return state
    return None


def migrate_save(state):
    """Migrate old saves to current version."""
    v = state.get("save_version", 0)
    if v < SAVE_VERSION:
        # Future migrations go here
        # if v < 2:
        #     state["new_field"] = default_value
        state["save_version"] = SAVE_VERSION
    return state


# ============================================================
# GAME LOGIC
# ============================================================

def calculate_production(state):
    """Calculate net resource production per sol."""
    production = {"power": 0, "food": 0, "water": 0, "materials": 0, "credits": 0}
    consumption = {"power": 0, "food": 0, "water": 0, "materials": 0, "credits": 0}

    for btype, count in state["buildings"].items():
        if count > 0 and btype in BUILDINGS:
            bdata = BUILDINGS[btype]
            for res, amount in bdata.get("production", {}).items():
                production[res] += amount * count
            for res, amount in bdata.get("consumption", {}).items():
                consumption[res] += amount * count

    # Population consumption
    pop = state["population"]
    consumption["food"] += pop * 0.5
    consumption["water"] += pop * 0.3

    net = {}
    for res in production:
        net[res] = production[res] - consumption[res]

    return production, consumption, net


def get_housing_capacity(state):
    """Get total housing capacity."""
    return state["buildings"].get("habitat", 0) * BUILDINGS["habitat"]["capacity"]


def process_turn(state):
    """Process one sol (turn)."""
    messages = []

    # Production
    prod, cons, net = calculate_production(state)
    for res, amount in net.items():
        state["resources"][res] = max(0, state["resources"].get(res, 0) + amount)

    # Check for starvation
    if state["resources"]["food"] <= 0:
        lost = random.randint(1, max(1, state["population"] // 5))
        state["population"] = max(0, state["population"] - lost)
        state["stats"]["colonists_lost"] += lost
        messages.append(f"  CRISIS: Food ran out! {lost} colonist(s) died.")
        state["morale"] = max(0, state["morale"] - 15)

    # Check for dehydration
    if state["resources"]["water"] <= 0:
        lost = random.randint(1, max(1, state["population"] // 5))
        state["population"] = max(0, state["population"] - lost)
        state["stats"]["colonists_lost"] += lost
        messages.append(f"  CRISIS: Water ran out! {lost} colonist(s) died.")
        state["morale"] = max(0, state["morale"] - 15)

    # Power outage effects
    if state["resources"]["power"] <= 0:
        messages.append("  WARNING: Power depleted! Buildings operating at reduced capacity.")
        state["morale"] = max(0, state["morale"] - 5)

    # Random events
    for event in EVENTS:
        if random.random() < event["chance"]:
            messages.append(f"\n  EVENT: {event['name']}")
            messages.append(f"  {event['description']}")
            for res, amount in event.get("effect", {}).items():
                state["resources"][res] = max(0, state["resources"].get(res, 0) + amount)
                sign = "+" if amount > 0 else ""
                messages.append(f"    {res}: {sign}{amount}")
            if "population_change" in event:
                change = event["population_change"]
                cap = get_housing_capacity(state)
                if state["population"] + change <= cap:
                    state["population"] += change
                    messages.append(f"    population: +{change}")
                else:
                    messages.append(f"    No room for new colonists! Build more habitats.")
            state["stats"]["events_survived"] += 1

    # Natural population growth (if happy and have capacity)
    cap = get_housing_capacity(state)
    if state["morale"] > 60 and state["population"] < cap and state["population"] > 0:
        if random.random() < 0.15:
            growth = 1
            state["population"] += growth
            messages.append(f"  A new colonist was born! Population: {state['population']}")

    # Morale adjustment
    if state["resources"]["food"] > state["population"] * 2:
        state["morale"] = min(100, state["morale"] + 2)
    if state["resources"]["water"] > state["population"] * 2:
        state["morale"] = min(100, state["morale"] + 1)
    if state["population"] > cap:
        state["morale"] = max(0, state["morale"] - 5)
        messages.append("  WARNING: Overcrowding! Build more habitats.")

    # Track stats
    state["stats"]["peak_population"] = max(state["stats"]["peak_population"], state["population"])

    # Earth updates every 10 sols
    if state["sol"] % 10 == 0:
        idx = state.get("earth_update_index", 0)
        if idx < len(EARTH_UPDATES):
            messages.append(f"\n  EARTH UPDATE: {EARTH_UPDATES[idx]}")
            state["earth_update_index"] = idx + 1

    state["sol"] += 1
    return messages


# ============================================================
# DISPLAY
# ============================================================

def clear():
    """Clear screen."""
    os.system("clear" if os.name == "posix" else "cls")


def morale_bar(morale):
    """Create a visual morale bar."""
    filled = int(morale / 5)
    empty = 20 - filled
    if morale >= 70:
        label = "Happy"
    elif morale >= 40:
        label = "Uneasy"
    else:
        label = "Critical"
    return f"[{'#' * filled}{'.' * empty}] {morale}% ({label})"


def display_status(state):
    """Display colony status."""
    prod, cons, net = calculate_production(state)
    cap = get_housing_capacity(state)

    print()
    print(f"  {'=' * 50}")
    print(f"  {state['colony_name']} Colony — Sol {state['sol']}")
    print(f"  {'=' * 50}")
    print()
    print(f"  Population: {state['population']}/{cap}   Morale: {morale_bar(state['morale'])}")
    print()
    print(f"  {'RESOURCE':<14} {'STOCK':>8} {'NET/SOL':>10}")
    print(f"  {'-' * 34}")
    for res in ["power", "food", "water", "materials", "credits"]:
        stock = state["resources"][res]
        n = net[res]
        sign = "+" if n > 0 else ""
        warning = " !!!" if stock <= 0 else " !" if stock < 10 else ""
        print(f"  {res.capitalize():<14} {stock:>8.1f} {sign}{n:>9.1f}{warning}")
    print()


def display_buildings(state):
    """Display buildings."""
    print(f"  {'BUILDING':<24} {'COUNT':>6}")
    print(f"  {'-' * 32}")
    for btype, count in state["buildings"].items():
        if btype in BUILDINGS:
            name = BUILDINGS[btype]["name"]
            print(f"  {name:<24} {count:>6}")
    print()


def display_build_menu(state):
    """Display what can be built."""
    print(f"\n  {'#':<4} {'BUILDING':<22} {'COST':<30} {'EFFECT'}")
    print(f"  {'-' * 75}")
    for i, (btype, bdata) in enumerate(BUILDINGS.items(), 1):
        cost_str = ", ".join(f"{v} {k}" for k, v in bdata["cost"].items())
        effects = []
        for k, v in bdata.get("production", {}).items():
            effects.append(f"+{v} {k}")
        for k, v in bdata.get("consumption", {}).items():
            effects.append(f"-{v} {k}")
        if "capacity" in bdata:
            effects.append(f"+{bdata['capacity']} housing")
        effect_str = ", ".join(effects)

        can_afford = all(
            state["resources"].get(r, 0) >= c
            for r, c in bdata["cost"].items()
        )
        marker = " " if can_afford else "X"
        print(f"  {i}{marker}  {bdata['name']:<22} {cost_str:<30} {effect_str}")
    print()
    print("  (X = can't afford)")


# ============================================================
# MAIN GAME LOOP
# ============================================================

def intro():
    """Display game intro."""
    clear()
    print()
    print("  ╔══════════════════════════════════════════════╗")
    print("  ║            E X O D U S                       ║")
    print("  ║        Space Colony Survival                  ║")
    print("  ╚══════════════════════════════════════════════╝")
    print()
    print("  The year is 2087. Earth is dying.")
    print("  Rising seas, toxic air, and resource wars have")
    print("  pushed humanity to the brink. You've been chosen")
    print("  to lead the first permanent colony on Mars.")
    print()
    print("  The fate of the human race rests on your shoulders.")
    print()


def game_over(state):
    """Handle game over."""
    clear()
    print()
    print("  ╔══════════════════════════════════════════════╗")
    print("  ║              COLONY LOST                      ║")
    print("  ╚══════════════════════════════════════════════╝")
    print()
    print(f"  {state['colony_name']} fell silent on Sol {state['sol']}.")
    print(f"  The last colonists perished far from home.")
    print()
    print(f"  Peak population: {state['stats']['peak_population']}")
    print(f"  Colonists lost:  {state['stats']['colonists_lost']}")
    print(f"  Events survived: {state['stats']['events_survived']}")
    print(f"  Buildings built: {state['stats']['buildings_built']}")
    print()
    print("  Humanity's hope dims, but perhaps another will try...")
    print()

    # Delete save
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)

    input("  Press Enter to exit...")


def main():
    intro()

    # Load or new game
    state = load_game()
    if state:
        print(f"  Save found: {state['colony_name']} — Sol {state['sol']}")
        choice = input("  Continue? (y/n): ").strip().lower()
        if choice != "y":
            confirm = input("  Start new game? This will erase your save. (y/n): ").strip().lower()
            if confirm == "y":
                state = None
            else:
                return

    if state is None:
        state = new_game()
        name = input("\n  Name your colony: ").strip()
        if not name:
            name = "New Hope"
        state["colony_name"] = name
        print(f"\n  {name} Colony established on Mars. Good luck, Commander.")
        print("  You start with 10 colonists, basic power, a farm, and water extraction.")
        input("\n  Press Enter to begin...")
        save_game(state)

    # Main loop
    while True:
        if state["population"] <= 0:
            game_over(state)
            return

        clear()
        display_status(state)
        display_buildings(state)

        print("  COMMANDS:")
        print("    [n] Next Sol    [b] Build    [s] Stats    [q] Save & Quit")
        print()
        cmd = input("  > ").strip().lower()

        if cmd == "q":
            save_game(state)
            print(f"\n  Game saved. Sol {state['sol']}. See you next time, Commander.")
            return

        elif cmd == "n":
            clear()
            print(f"\n  --- Sol {state['sol']} ---")
            messages = process_turn(state)
            if messages:
                for msg in messages:
                    print(msg)
            else:
                print("  A quiet sol passes. All systems nominal.")
            save_game(state)
            input("\n  Press Enter to continue...")

        elif cmd == "b":
            clear()
            display_status(state)
            display_build_menu(state)
            choice = input("  Build # (or 'c' to cancel): ").strip()
            if choice == "c":
                continue
            try:
                idx = int(choice) - 1
                btypes = list(BUILDINGS.keys())
                if 0 <= idx < len(btypes):
                    btype = btypes[idx]
                    bdata = BUILDINGS[btype]

                    # Check cost
                    can_afford = all(
                        state["resources"].get(r, 0) >= c
                        for r, c in bdata["cost"].items()
                    )
                    if not can_afford:
                        print(f"\n  Not enough resources to build {bdata['name']}!")
                        input("  Press Enter...")
                        continue

                    # How many?
                    qty_str = input(f"  How many {bdata['name']}? (1): ").strip()
                    qty = int(qty_str) if qty_str else 1
                    qty = max(1, qty)

                    # Check cost for qty
                    can_afford = all(
                        state["resources"].get(r, 0) >= c * qty
                        for r, c in bdata["cost"].items()
                    )
                    if not can_afford:
                        print(f"\n  Not enough resources for {qty}x {bdata['name']}!")
                        input("  Press Enter...")
                        continue

                    # Build
                    for r, c in bdata["cost"].items():
                        state["resources"][r] -= c * qty
                    state["buildings"][btype] = state["buildings"].get(btype, 0) + qty
                    state["stats"]["buildings_built"] += qty
                    print(f"\n  Built {qty}x {bdata['name']}!")
                    save_game(state)
                    input("  Press Enter...")
                else:
                    print("  Invalid choice.")
                    input("  Press Enter...")
            except (ValueError, IndexError):
                print("  Invalid input.")
                input("  Press Enter...")

        elif cmd == "s":
            clear()
            print(f"\n  {'=' * 40}")
            print(f"  {state['colony_name']} Colony Statistics")
            print(f"  {'=' * 40}")
            print(f"  Current Sol:      {state['sol']}")
            print(f"  Population:       {state['population']}")
            print(f"  Peak Population:  {state['stats']['peak_population']}")
            print(f"  Colonists Lost:   {state['stats']['colonists_lost']}")
            print(f"  Buildings Built:  {state['stats']['buildings_built']}")
            print(f"  Events Survived:  {state['stats']['events_survived']}")
            print()
            total_buildings = sum(state["buildings"].values())
            print(f"  Total Buildings:  {total_buildings}")
            print(f"  Save Version:     {state['save_version']}")
            print()
            input("  Press Enter...")


if __name__ == "__main__":
    main()
