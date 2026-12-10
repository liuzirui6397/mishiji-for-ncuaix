init:
    image player_idle = "images/player_idle.png"
    image player_walk = "images/player_walk.png"
    image player_attack = "images/player_attack.png"
    image player_hurt = "images/player_hurt.png"
    image enemy_idle = "images/enemy_idle.png"
    image enemy_walk = "images/enemy_walk.png"
    image enemy_attack = "images/enemy_attack.png"
    image enemy_hurt = "images/enemy_hurt.png"

init python:
    import pygame
    fight = {}

    def fight_reset():
        fight.clear()
        
        # 动态判断当前城市，加载对应背景
        bg = "fight_bg_chengdu.png"
        if current_city == "西安":
            bg = "fight_bg_xian.png"
        elif current_city == "广州":
            bg = "fight_bg_guangzhou.png"
            
        fight.update({
            "bg": bg, 
            "p_hp": 100, "p_state": "idle", "p_state_t": 0.0, "p_atk_cd": 0.0,
            "e_hp": 100, "e_state": "idle", "e_state_t": 0.0, "e_atk_cd": 0.0,
            "finished": False, "result": ""
        })

    def fight_update():
        if fight["finished"]: return
        keys = pygame.key.get_pressed()
        dt = 1.0 / 60.0
        
        # 冷却计时
        fight["p_atk_cd"] = max(0, fight["p_atk_cd"] - dt)
        fight["e_atk_cd"] = max(0, fight["e_atk_cd"] - dt)
        fight["p_state_t"] = max(0, fight["p_state_t"] - dt)
        fight["e_state_t"] = max(0, fight["e_state_t"] - dt)

        # 玩家按 J 攻击
        if keys[pygame.K_j] and fight["p_atk_cd"] <= 0 and fight["p_state"] != "attack":
            fight["p_state"] = "attack"
            fight["p_state_t"] = 0.3
            fight["p_atk_cd"] = 0.6
            fight["e_hp"] = max(0, fight["e_hp"] - 10)
            fight["e_state"] = "hurt"  # 土匪受伤
            fight["e_state_t"] = 0.3

        # 土匪自动反击（每 2 秒打你一下）
        if fight["e_atk_cd"] <= 0 and fight["e_hp"] > 0:
            fight["e_state"] = "attack"
            fight["e_state_t"] = 0.3
            fight["e_atk_cd"] = 2.0
            fight["p_hp"] = max(0, fight["p_hp"] - 10)
            fight["p_state"] = "hurt"  # 熊猫受伤
            fight["p_state_t"] = 0.3

        # 状态恢复
        if fight["p_state_t"] <= 0 and fight["p_state"] in ["attack", "hurt"]:
            fight["p_state"] = "idle"
        if fight["e_state_t"] <= 0 and fight["e_state"] in ["attack", "hurt"]:
            fight["e_state"] = "idle"

        # 胜负判定
        if fight["e_hp"] <= 0:
            fight["finished"] = True
            fight["result"] = "win"
        elif fight["p_hp"] <= 0:
            fight["finished"] = True
            fight["result"] = "lose"

        renpy.restart_interaction()

screen fight_screen():
    modal True
    # 强制隐藏下方的默认快捷菜单
    on "show" action SetVariable("quick_menu", False)
    on "hide" action SetVariable("quick_menu", True)

    add fight["bg"] at Transform(fit="cover")
    
    timer 0.016 repeat True action Function(fight_update)
    
    # ==========================================
    # 固定位置显示图片 (xysize 强制限制大小)
    # ==========================================
    # 玩家（左边）
    if fight["p_state"] == "attack":
        add "player_attack" xpos 200 ypos 300 xysize (300, 400)
    elif fight["p_state"] == "hurt":
        add "player_hurt" xpos 200 ypos 300 xysize (300, 400)
    else:
        add "player_idle" xpos 200 ypos 300 xysize (300, 400)

    # 土匪（右边）
    if fight["e_state"] == "attack":
        add "enemy_attack" xpos 800 ypos 300 xysize (300, 400)
    elif fight["e_state"] == "hurt":
        add "enemy_hurt" xpos 800 ypos 300 xysize (300, 400)
    else:
        add "enemy_idle" xpos 800 ypos 300 xysize (300, 400)

    # 血条
    frame:
        xpos 30
        ypos 24
        background Solid("#00000099")
        padding (12, 10)
        text ("熊猫 %d / 100" % fight["p_hp"]) size 20 color "#ffffff"

    frame:
        xalign 1.0
        xoffset -30
        ypos 24
        background Solid("#00000099")
        padding (12, 10)
        text ("土匪 %d / 100" % fight["e_hp"]) size 20 color "#ffffff"
    # 玩家操作提示框（黄字黑底）
    frame:
        xalign 0.5
        ypos 650
        background Solid("#000000aa")
        padding (20, 10)
        text " 【J】 攻击" size 32 color "#ffd700" bold True


    if fight["finished"]:
        timer 1.0 action Return()

label fight_start:
    $ fight_reset()
    call screen fight_screen
    
    if fight["result"] == "win":
        jump fight_win
    else:
        jump fight_lose

label fight_win:
    # 根据城市跳转到不同的战后剧情
    if current_city == "成都":
        jump win_chengdu
    elif current_city == "西安":
        jump win_xian
    elif current_city == "广州":
        jump win_guangzhou

label fight_lose:
    # 根据城市跳转到不同的失败剧情
    if current_city == "成都":
        jump lose_chengdu
    elif current_city == "西安":
        jump lose_xian
    elif current_city == "广州":
        jump lose_guangzhou