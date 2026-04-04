import win32gui
import win32api
import win32con
import time
import pyautogui as pg
import pyperclip
import socket
import requests
import pytesseract as pytes
from PIL import Image

from config import *

# РЕЮЗАБЛ ФАНКШНС ЛАНДАН ОСКФОРД ИНГЛИШ
def move_to_default_positions():
    send_local_cmd("move_to_default_positions")
    for i in range(len(characters)):
        activate_window(characters[i])
        time.sleep(0.5)
        pg.doubleClick(coords_list_str1)
    time.sleep(0.5)

def macros_mob():
    send_local_cmd("macros_mob")
    pg.press(pilot_macros_mob)
    time.sleep(0.1)

def macros_boss():
    send_local_cmd("macros_boss")
    pg.press(pilot_macros_boss)
    time.sleep(0.1)

# ГОРОД ИСТОКОВ
def handle_quests():
    activate_window(characters[0])
    pg.click(quest_list_btn)
    time.sleep(0.5)
    for _ in range(5):
        pg.click(first_quest_str)
        time.sleep(0.1)
        pg.click(decline_quest_btn)
        time.sleep(0.1)
        pg.press('y')
        time.sleep(0.3)
    pg.click(quest_list_btn)

def repair_all():
    send_local_cmd("repair_all")
    activate_window(characters[0])
    left_click_all(inventory_btn)
    left_click_all(inventory_shop_btn)
    left_click_all(repair_all_btn)
    left_click_all(confirm)
    left_click_all(inventory_shop_close_btn)
    time.sleep(1)

def clear_system_cache():
    send_local_cmd("clear_system_cache")
    activate_window("Mem Reduct")
    time.sleep(1)
    pg.click(clean_mem_btn)
    time.sleep(5)

def enter_gui():
    activate_window(characters[0])
    pg.doubleClick(coords_list_str1)
    time.sleep(10)
    img_click('imgs/enter_npc_name.bmp', screen_region, 0.5)
    time.sleep(2)
    pg.click(dialogue_str2)
    time.sleep(0.5)
    pg.click(dialogue_str1)
    time.sleep(0.5)
    pg.click(dialogue_str1)

# ГУЙ МУ
def check_location():
    try:
        pg.locateOnScreen('imgs/location_unchanged.bmp', region=location_region, confidence=0.5)
        time.sleep(1)
        tg_log("лока не сменилась, пробую перезапустить")
        state.gui_stage = "outside"
        return True
    except:
        return False

def move_to_resp_via_cl(coords):
    pg.click(cl_input_string)
    pg.press('backspace', presses=10)
    pyperclip.copy(coords)
    pg.hotkey('ctrl', 'v')
    pg.click(cl_input_send)
    pg.write('1')
    pg.click(cl_input_confirm)
    while True:
        pg.doubleClick(move_to_resp_coords)
        time.sleep(0.3)
        try:
            automoving = pg.locateOnScreen('imgs/automoving.bmp', region=automoving_region, confidence=0.6)
        except Exception:
            automoving = None
        if automoving:
            continue
        else:
            pg.click(move_to_resp_coords)
            time.sleep(0.5)
            pg.click(delete_coord)
            time.sleep(0.2)
            pg.click(confirm)
            break

def move_to_resp():
    send_local_cmd("follow_party_leader")
    pg.press("follow_party_leader")
    for coords in needed_coords:
        move_to_resp_via_cl(coords)

def start_gui():
    activate_window(characters[0])
    img_click('imgs/start_npc_name.bmp', screen_region, 0.6)
    time.sleep(1)
    pg.click(dialogue_str2)
    time.sleep(0.5)
    pg.click(dialogue_str1)
    time.sleep(0.5)
    pg.click(dialogue_str1)
    time.sleep(0.5)
    pg.click(dialogue_str1)
    time.sleep(1)

def check_current_count():
    activate_window(characters[0])
    pg.click(quest_list_btn)
    time.sleep(0.5)
    screenshot = pg.screenshot(region=zastava_region)
    time.sleep(0.5)
    pg.click(quest_list_btn)
    for i in range(3):
        try:
            img = Image.frombytes('RGB', screenshot.size, screenshot.tobytes())
            text = pytes.image_to_string(img, lang="rus")
            lines = text.split("\n")
            count = sum(1 for line in lines if "Защитник" in line)
        except Exception as e:
            print(f"{e}")
    zastava = 10 - count
    return zastava

def gui_is_not_started():
    if check_current_count() == 10:
        return True
    else:
        tg_log("квест запущен")
        return False

def equip_book():
    for i in range(len(characters)):
        activate_window(characters[i])
        pg.click(inventory_btn)
        a = 0
        pg.moveTo(inventory_center)
        for l in range(10):
            pg.scroll(1)
            time.sleep(0.1)
        time.sleep(0.5)
        while a <= 10:
            try:
                loc = pg.locateOnScreen("imgs/book.bmp", region=book_region, confidence=0.6)
                if loc:
                    pg.click(loc, button='right')
                    time.sleep(0.3)
                    break
            except:
                pg.scroll(-1)
                a += 1
                time.sleep(0.3)
        pg.click(inventory_btn)
    time.sleep(0.5)

def mobs_tabbing():
    try:
        boss = pg.locateOnScreen("imgs/95.bmp", region=target_region, confidence=0.7)
        time.sleep(0.1)
        macros_mob()
        time.sleep(7)
        macros_boss()
        pg.press(four_legs_btn)
        time.sleep(1)
        is_fighting = True
        while is_fighting:
            pg.click(macros_boss_btn)
            time.sleep(0.1)
            activate_window(characters[1])
            try:
                sinobuff = pg.locateOnScreen("imgs/buff.bmp", region=status_bar_region, confidence=0.7)
                if sinobuff:
                    pass
            except:
                pg.click(rebuff_btn)
            try:
                boss = pg.locateOnScreen("imgs/95.bmp", region=target_region, confidence=0.7)
            except:
                macros_boss()
                activate_window(characters[0])
                pg.press(four_legs_btn)
                is_fighting = False
            time.sleep(0.5)
            pg.click(looting_btn)
            time.sleep(2)
            pg.click(masslooting_btn)
            move_to_default_positions()
            state.current_count = check_current_count()
    except:
        if str(pg.pixel(starthp[0], starthp[1])) == red:
            pg.click(macros_boss_btn)
            pg.press("Tab")
            time.sleep(0.5)
        else:
            pg.press("Tab")
            time.sleep(0.5)

# ОБЩИЕ ФУНКЦИИ
def activate_window(title):
    hwnd = win32gui.FindWindow(None, title)
    if not hwnd:
        print(f"Окно '{title}' не найдено")
        return
    try:
        foreground = win32gui.GetForegroundWindow()
        if hwnd == foreground:
            return
        if win32gui.IsIconic(hwnd):
            win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
            time.sleep(0.05)
        win32api.keybd_event(win32con.VK_MENU, 0, 0, 0)
        win32gui.SetForegroundWindow(hwnd)
        win32api.keybd_event(win32con.VK_MENU, 0, win32con.KEYEVENTF_KEYUP, 0)
    except Exception as e:
        print(f"Не удалось активировать окно '{title}': {e}")
    time.sleep(0.5)

def img_click(img, zone, conf):
    try:
        loc=pg.locateOnScreen(img, region=zone, confidence=conf)
        if loc:
            pg.click(loc)
    except Exception as e:
        print(f'{e}')

def send_local_cmd(command):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            s.connect((SECONDARY_PC_IP, 5555))
            s.sendall(command.encode('utf-8'))
    except Exception as e:
        print(f"{e}")

def tg_log(message):
    print(message)
    try:
        requests.get(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            params={"chat_id": CHAT_ID, "text": f"{COMPUTER_NAME} вещает: {message}"},
            proxies=proxy
        )
    except Exception as e:
        print(f"{e}")

def left_click_all(coords):
    pg.moveTo(coords)
    time.sleep(0.1)
    pg.press(pilot_left_click)
    time.sleep(0.5)

def camera_scroll(count, pm):
    for i in range(count):
        pg.scroll(pm, x=screen_center[0], y=screen_center[1])

def set_camera():
    activate_window(characters[0])
    pg.moveTo(screen_center)
    time.sleep(1.5)
    pg.mouseDown(button='right')
    pg.moveRel(0, 1000, duration=1)
    pg.mouseUp(button='right')
    time.sleep(1)
    pg.mouseDown(button='right')
    pg.moveRel(20, 0, duration=1)
    pg.mouseUp(button='right')
    camera_scroll(scroll_up_down, -1)
    time.sleep(1)
    camera_scroll(scroll_up_down, 1)
    time.sleep(3)
