import pyautogui
import time
import random

cross_button = {"x_coord": 1820, "y_coord": 35}
pyautogui.moveTo(cross_button["x_coord"], cross_button["y_coord"],  duration=0.2)
""" pyautogui.screenshot(region = (cross_button["x_coord"], cross_button["y_coord"], 60, 60)).save("referense_cross_img" + ".png") """

pyautogui.screenshot(region = (cross_button["x_coord"], cross_button["y_coord"], 60, 60)).save("cross_img" + "/s_" + str(random.randint(1, 9999)) + ".png")

start_button = {"x_coord": 1720, "y_coord": 930}
again_button = {"x_coord": 1080, "y_coord": 930}

average_loop_time = int(input("What is average loop time?(seconds): "))
total_try = int(input("How many attempts?: "))

def start_raid():
  pyautogui.moveTo(start_button["x_coord"], start_button["y_coord"],  duration=0.2)
  pyautogui.click()
  time.sleep(1)
  pyautogui.click()

  while total_try > 0:
    time.sleep(average_loop_time)

    pyautogui.moveTo(again_button["x_coord"], again_button["y_coord"],  duration=0.2)
    pyautogui.click()
    total_try -= 1

start_raid()