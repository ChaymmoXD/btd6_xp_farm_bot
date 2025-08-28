import pyautogui
import time
import keyboard
import bloons_farmer_functions as bff

def click(coords):
    pyautogui.moveTo(coords)
    pyautogui.click()
def install_troop(coords_troop,key_troop,a,b,c):
    keyboard.press(key_troop)
    keyboard.release(key_troop)
    time.sleep(1)
    click(coords_troop)
    time.sleep(0.3)    
    click(coords_troop)
    for el in range(a):
        keyboard.press(',')
        keyboard.release(',')
        time.sleep(0.3)    
    for el in range(b):
        keyboard.press('.')
        keyboard.release('.')
        time.sleep(0.3)    
    for el in range(c):
        keyboard.press('/')
        keyboard.release('/')
        time.sleep(0.3)    
def inferno_play():
    coords_sniper = [1520,568]
    key_sniper = 'z'
    
    coords_alchy = [1550,628]
    key_alchy='f'
    
    coords_house = [1576,498]
    key_house='k'
    
    install_troop(coords_sniper,key_sniper,0,2,4)
    install_troop(coords_alchy,key_alchy,4,0,2)
    install_troop(coords_house,key_house,2,0,0)
    
    keyboard.press_and_release(' ')
    time.sleep(0.5)
    keyboard.press_and_release(' ')
def main_function():
    while not keyboard.is_pressed('`'):
        time.sleep(1)
        ok = False
        sc= bff.check_screen()
        for el in sc:
            if el is not None:
                click(el)
                print(f"{sc.index(el)} {el}")
                ok = True
                break
        if sc[4] is not None:
            time.sleep(6)
            ph = bff.find_image_on_screen('ok_button.png',0.7)
            click(ph)
            time.sleep(1)
            inferno_play()
        if not ok:
            print("*")
            time.sleep(10)
            
if __name__=='__main__':
    time.sleep(1)
    main_function()
