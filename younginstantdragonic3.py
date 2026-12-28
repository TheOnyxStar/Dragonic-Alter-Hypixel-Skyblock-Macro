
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

        m.chat("/backpacks")
        time.sleep(random.uniform(1, 1.5))

        # Shift-click S1-S9
        shift_click(750, 830)   # S1
        shift_click(800, 830)   # S2
        shift_click(835, 830)   # S3
        shift_click(900, 830)   # S4
        shift_click(950, 830)   # S5
        shift_click(1000, 830)  # S6
        shift_click(1050, 830)  # S7
        shift_click(1100, 830)  # S8
        shift_click(1150, 830)  # S9
        
        # Shift-click Inventory bar 1
        shift_click(750, 630)   # S1
        shift_click(800, 630)   # S2
        shift_click(835, 630)   # S3
        shift_click(900, 630)   # S4
        shift_click(950, 630)   # S5
        shift_click(1000, 630)  # S6
        shift_click(1050, 630)  # S7
        shift_click(1100, 630)  # S8
        shift_click(1150, 630)  # S9       
        
        # Shift-click Inventory Bar 2
        shift_click(750, 690)   # S1
        shift_click(800, 690)   # S2
        shift_click(835, 690)   # S3
        shift_click(900, 690)   # S4
        shift_click(950, 690)   # S5
        shift_click(1000, 690)  # S6
        shift_click(1050, 690)  # S7
        shift_click(1100, 690)  # S8
        shift_click(1150, 690)  # S9
        
        time.sleep(random.uniform(1, 2))

        # Opens Bazaar and crafts leather boots
        m.echo("No leather boots found. Opening Bazaar...")
        m.chat("/bz")
        
        
        # Holy Dragon Fragment Instant buy

        for i in range(1):

            m.chat("/bz")

            time.sleep(random.uniform(.3, .5))

# Combat Section
            pyautogui.moveTo(x=750,y=380)
            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=750, y=380)

# Click into end section
            pyautogui.moveTo(x=1000,y=380)
            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=1000, y=380)
             
# Click into dragon fragments
            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=1000, y=360)
            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=1000, y=360)
# Click young dragon fragments
            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=1000, y=360)

    
# Instant Buy 
            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=800, y=380)
            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=800, y=380)
            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=1110, y=380)
            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=1110, y=380)
    
# Type in order
            time.sleep(random.uniform(.5, .7))
            pyautogui.write('800', interval=.1)
            pyautogui.press('enter')
        
    # Confirm buy

            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=900, y=380)
            time.sleep(random.uniform(.5, .7))
            pyautogui.moveTo(x=950, y=380)
            time.sleep(random.uniform(.5, .7))
            pyautogui.click(x=950, y=380)

            # time.sleep(random.uniform(1, 2))
            # pyautogui.click(x=1010, y=530)
            # time.sleep(random.uniform(1, 2))
            # pyautogui.click(x=820, y=420)
            # time.sleep(random.uniform(.5, 1))
            # pyautogui.click(x=820, y=420)
            # time.sleep(random.uniform(1, 2))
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
            time.sleep(random.uniform(.05, .1))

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