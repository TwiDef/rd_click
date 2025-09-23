import os
import time
import pyautogui
import logging
from skimage.metrics import mean_squared_error
from skimage.transform import resize
from skimage.io import imread

# some magic for logging
logging.basicConfig(format='%(levelname)s:%(message)s', level=logging.DEBUG)
logging.getLogger('PIL').setLevel(logging.WARNING)

"99.99 - 100%: same cross_img"
"< 93.70%: difference cross_img"

cross_button = {"x_coord": 1820, "y_coord": 35}
start_button = {"x_coord": 1720, "y_coord": 930}
again_button = {"x_coord": 1080, "y_coord": 930}

average_loop_time = int(input("What is average loop time?(in seconds): "))
total_try = int(input("How many attempts?: "))

def compare_images():

  # save current cross_img
  pyautogui.moveTo(cross_button["x_coord"], cross_button["y_coord"],  duration=0.2)
  pyautogui.screenshot(region = (cross_button["x_coord"], cross_button["y_coord"], 60, 60)).save("cross_img/" + "current_cross_img.png")

  # open and convert images
  img_ref = imread("cross_img/" + "referense_cross_img.png", as_gray=True)
  img_curr = imread("cross_img/" + "current_cross_img.png", as_gray=True)

  # convert images/resize images
  img_ref_resized = resize(img_ref, (512, 512), anti_aliasing=True)
  img_curr_resized = resize(img_curr, (512, 512), anti_aliasing=True)

  # seek the difference between referense image and current image (in %)
  mse = mean_squared_error(img_ref_resized, img_curr_resized)
  max_possible_mse = 1.0 
  similarity_percentage = toFixed((1 - (mse / max_possible_mse)) * 100, 3)
  
  # define similarity
  if similarity_percentage > 94:
    return False
  else:
    return True

def toFixed(num, digits=0):
  return float(f"{num:.{digits}f}")

def remove_image():
  try:
    os.remove("cross_img/current_cross_img.png")
    print(f"Image deleted successfuly")
  except FileNotFoundError:
    print(f"Error: Image not found")
  except Exception as e:
    print(f"Error with delete image: {e}")

def start_raid(total_try):
  remove_image()

  pyautogui.moveTo(start_button["x_coord"], start_button["y_coord"],  duration=0.2)
  pyautogui.click()
  time.sleep(1)
  pyautogui.click()

  while total_try > 0:
    logging.info(f" current attempt is: {total_try} ")
    remove_image()
    time.sleep(average_loop_time)
    diff_flag = compare_images()

    if not diff_flag:
      time.sleep(1)
      pyautogui.click()
      remove_image()
      pyautogui.moveTo(again_button["x_coord"], again_button["y_coord"],  duration=0.2)
      pyautogui.click()
      total_try -= 1

    pyautogui.moveTo(again_button["x_coord"], again_button["y_coord"],  duration=0.2)
    pyautogui.click()
    total_try -= 1

start_raid(total_try)
print("You're characters feeling stronger!")