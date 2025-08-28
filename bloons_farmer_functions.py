import pyautogui
import cv2
import numpy as np
import time

#image_paths = ["play_button.png", "infernal_map.png", "expert_logo.png", "easy_logo.png", "deflation_logo.png", "home_button.png", "next_button.png", "x_button.png"]

#confidence_threshold = 0.8

def find_image_on_screen(image_path, confidence=0.8):
    # Take a screenshot of the screen
    screenshot = pyautogui.screenshot()
    screenshot = np.array(screenshot)
    screenshot = cv2.cvtColor(screenshot, cv2.COLOR_RGB2BGR)

    template = cv2.imread(image_path, cv2.IMREAD_COLOR)

    result = cv2.matchTemplate(screenshot, template, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

    # Check if the match is above the confidence threshold
    if max_val >= confidence:
        # Get the center of the matched area
        template_width, template_height = template.shape[1], template.shape[0]
        center_x = max_loc[0] + template_width // 2
        center_y = max_loc[1] + template_height // 2
        return center_x, center_y
    else:
        return None

def check_screen():
    sc=[]
    ph = find_image_on_screen('play_button.png',0.7)
    sc.append(ph)
    ph = find_image_on_screen('infernal_map.png',0.7)
    sc.append(ph)
    ph = find_image_on_screen('expert_logo.png',0.7)
    sc.append(ph)
    ph = find_image_on_screen('easy_logo.png',0.7)
    sc.append(ph)
    ph = find_image_on_screen('deflation_logo.png',0.7)
    sc.append(ph)
    ph = find_image_on_screen('home_button.png',0.7)
    sc.append(ph)
    ph = find_image_on_screen('next_button.png',0.7)
    sc.append(ph)
    ph = find_image_on_screen('x_button.png',0.7)
    sc.append(ph)
    return sc

