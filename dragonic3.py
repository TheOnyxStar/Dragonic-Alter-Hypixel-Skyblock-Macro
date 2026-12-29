
# This script is for holy dragon, young dragon, and unstable dragon

import minescript as m
import time
import random
import pyautogui

m.echo("PyAutoGUI successfully imported!")
m.echo("Dragonic Script Start")


# Check if leather boots exist in inventory
def has_leather_boots():
    inventory = m.player_inventory()

    if inventory is None:
        return False

    for item in inventory:
        if item is not None and item.item == "minecraft:leather_boots":
            return True

    return False


#shift-click function (S1-S9 only)
def shift_click(x, y):
    pyautogui.keyDown("shift")
    pyautogui.moveTo(x, y)
    time.sleep(0.05)
    pyautogui.click()
    time.sleep(0.05)
    pyautogui.keyUp("shift")
    time.sleep(random.uniform(.05, .1))


# Keep running until stopped
while True:

    # Check if boots are available
    if not has_leather_boots():

        m.chat("/bz")
        time.sleep(random.uniform(1, 1.5))
        pyautogui.moveTo(x=850, y=540)
        time.sleep(random.uniform(.1, .2))
        pyautogui.click(x=850, y=540)
        time.sleep(random.uniform(.5, 1))
        pyautogui.moveTo(x=850, y=420)
        time.sleep(random.uniform(.5, 1))
        pyautogui.click(x=850, y=420)   
        pyautogui.press("esc")



        time.sleep(random.uniform(1, 2))

        # Opens Bazaar and crafts leather boots
        m.echo("No leather boots found. Opening Bazaar...")
        m.chat("/bz")
        time.sleep(random.uniform(1, 2))
        pyautogui.click(x=1010, y=530)
        time.sleep(random.uniform(1, 2))
        pyautogui.moveTo(x=820, y=420)
        time.sleep(random.uniform(.5, 1))
        pyautogui.click(x=820, y=420)
        time.sleep(random.uniform(1, 2))
        pyautogui.press("esc")
        m.chat("/craft")
        time.sleep(random.uniform(1, 2))
        pyautogui.click(x=1180, y=500)
        time.sleep(random.uniform(1, 2))
        pyautogui.moveTo(940, 320)
        time.sleep(random.uniform(.1, .2))
        pyautogui.click(940, 320)
        time.sleep(random.uniform(1, 2))
        for i in range(20):
            pyautogui.click(940, 320)
            time.sleep(random.uniform(.1, .2))

            pyautogui.keyDown("shift")
            pyautogui.click(940, 320)
            pyautogui.keyUp("shift")
        time.sleep(random.uniform(1, 2))
        pyautogui.press("esc")

    # Get item in hand
    hands = m.player_hand_items()

    if hands.main_hand is not None:
        m.echo(str(hands.main_hand["item"]))
    else:
        m.echo("Main hand is empty")

    # Find leather boots
    inventory = m.player_inventory()

    for item in inventory:
        if item is not None and item.item == "minecraft:leather_boots":
            m.echo("Found leather boots")

            if item.slot >= 1:
                hotbar_slot = m.player_inventory_slot_to_hotbar(item.slot)
                m.player_press_use(True)
                time.sleep(0.2)
                m.player_press_use(False)
                break
    else:
        m.echo("Couldn't find leather boots")

    # Click chest slot
    pyautogui.click(x=950, y=430)

    # Wait before repeating
    time.sleep(random.uniform(5.5, 6.5))

# code done
