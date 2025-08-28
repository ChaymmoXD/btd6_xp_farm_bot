import pyautogui
import time

time.sleep(3)
location = pyautogui.locateOnScreen("btd6_Bot/play_button.png",confidence=0.8)
pyautogui.moveTo(location)
print(location)