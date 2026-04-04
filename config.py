#STATES
class State:
    def __init__(self):
        self.gui_stage = "outside"
        self.count_gui = 0
        self.last_count = 0
        self.current_count = 0

state = State()

#CONFIG
starthp = (870, 38)
red="(199, 50, 49)"
steward_minmap_color = (255, 117, 3)
max_attempts = 50
scroll_up_down=42
screen_center = (960, 525)

#REQUESTS
SECONDARY_PC_IP = "внутренний айпишник для общения в одной локалке"
CHAT_ID = "либо свой тг айди, либо айдишник чата, куда добавишь бота с доступом к сообщениям"
TOKEN = "токен бота в тг через фазербота"
proxy = {
    #тут в формате словаря "http": "протокол, айпи, логопасс" + "https": "сэйм"
}
COMPUTER_NAME = ""


characters = ["TA01", "HW01", "EP01"]

needed_coords = [
    "360 514", "363 510", "375 510", "377 517", "388 515",
    "395 522", "399 522", "400 508", "401 503", "405 503"
]

#HOTKEYS
pilot_party_accept = "0"
pilot_left_click = "1"
pilot_macros_mob = "2"
pilot_macros_boss = "3"
pilot_macros_dotab = "4"
pilot_follow = "5"
party_list_hotkey = "f1"
friend_list_hotkey = "f7"

#CHARS_SKILLSET
macros_waves_btn = (993, 961)
macros_boss_btn = (1032, 963)
macros_dotab_btn = (1106, 964)
rebuff_btn = (1066, 961)
portal_btn = (1178, 964)
blink_btn = (967, 1015)
mass_skill_btn = (1011, 1014)
four_legs_btn = (1141, 962)
looting_btn = (1216, 961)
masslooting_btn = (1268, 1015)

#COORDS_LIST
coords_list_str1 = (1720, 375)
coords_list_str2 = (1720, 390)
coords_list_str3 = (1720, 405)
coords_list_str4 = (1720, 420)
coords_list_str5 = (1720, 435)

cl_input_string = (1798, 353)
cl_input_send = (1835, 350)
cl_input_confirm = (939, 548)
move_to_resp_coords = (1717, 449)
delete_coord = (1804, 694)

#UI_ELEMENTS
dialogue_str1 = (230, 510)
dialogue_str2 = (230, 525)
dialogue_str3 = (230, 540)
confirm = (937, 541)
inventory_btn = (1684, 1024)
inventory_center = (160, 925)
inventory_shop_btn = (189, 1016)
inventory_shop_close_btn = (646, 462)
repair_all_btn = (616, 938)
quest_list_btn = (1753, 1020)
first_quest_str = (89, 509)
decline_quest_btn = (239, 843)
self_target = (42, 53)
recast_dungeon_btn = (1743, 41)
invite_right1=(98, 679)
invite_right2=(100, 697)
invite_right3=(106, 715)
invite_right4=(116, 735)
invite_right5=(110, 748)
invite_left1=(177, 701)
invite_left2=(166, 721)
invite_left3=(173, 740)
invite_left4=(180, 760)
invite_left5=(177, 775)
clean_mem_btn = (955, 695)

#REGIONS
screen_region = (0, 0, 1920, 1050)
location_region = (1692, 2, 150, 25)
zastava_region = (10, 485, 190, 340)
automoving_region = (840, 640, 240, 150)
book_region = (0, 850, 325, 160)
target_region = (857, 48, 80, 20)
status_bar_region = (65, 95, 200, 45)