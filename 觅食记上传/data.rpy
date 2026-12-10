# 全局状态变量
default unlocked_level = 1
default eaten_cd_1 = False
default eaten_cd_2 = False
default eaten_xa_1 = False
default eaten_xa_2 = False
default eaten_gz_1 = False
default eaten_gz_2 = False

# 定义角色（带专属颜色）
define panda = Character("熊猫", who_color="#4CAF50")
define vendor = Character("小贩", who_color="#FF9800")
define bandit = Character("山贼", who_color="#E91E63")

# ================== 开场大独白（带图片） ==================
label start:
    # 开场图片：熊猫吃竹子
    scene expression "intro_panda.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    with dissolve
    
    "（清晨，成都大熊猫繁育研究基地，竹林里很安静。）"
    panda "唉……"
    panda "今天又是吃竹子，昨天也是吃竹子，上个月也是吃竹子。"
    panda "虽然竹子很脆很甜，但是……我好歹也是一只走南闯北的国宝啊！"
    "（熊猫从背后掏出一张皱巴巴的旧报纸，上面印着各地的美食照片。）"
    panda "听说外面的世界，有红油滚滚的担担面，有肉汁四溢的肉夹馍，还有晶莹剔透的虾饺……"
    panda "不行！我的熊生不能只有竹子！"
    panda "我要去寻找真正的中国美食！我要写一本前无古人的《觅食记》！"
    "（熊猫背起行囊，趁着饲养员没注意，偷偷溜出了大门。）"
    jump map_loop

# ================== 主地图 ==================
label map_loop:
    scene expression "map_bg.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    "（熊猫站在高处，展开了一张古老的美食地图。）"
    call screen map_screen
screen map_screen():
    add "map_bg.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    
    # 成都按钮
    textbutton "成都":
        action Jump("travel_chengdu")
        xpos 200 
        ypos 500 
        text_size 45
        text_color "#ffffff"           # 文字白色
        text_hover_color "#ffd700"     # 鼠标放上去变金色
        background Solid("#c45c26")    # 按钮底色（橙色/砖红色）
        hover_background Solid("#e07a3d") # 悬停时的颜色
        padding (40, 15)               # 给按钮加内边距，显得大一点
        xminimum 150                   # 限制按钮最小宽度
    
    # 西安按钮
    if unlocked_level >= 2:
        textbutton "西安":
            action Jump("travel_xian")
            xpos 500 
            ypos 400 
            text_size 45
            text_color "#ffffff"
            text_hover_color "#ffd700"
            background Solid("#c45c26")
            hover_background Solid("#e07a3d")
            padding (40, 15)
            xminimum 150
    else:
        # 迷雾状态下，用半透明黑色框挡住
        frame:
            xpos 450 
            ypos 350
            xysize (150, 150)
            background Solid("#00000088") # 半透明黑底
            add "fog.png" xysize (150, 150) # 你的迷雾图
            
    # 广州按钮
    if unlocked_level >= 3:
        textbutton "广州":
            action Jump("travel_guangzhou")
            xpos 800 
            ypos 500 
            text_size 45
            text_color "#ffffff"
            text_hover_color "#ffd700"
            background Solid("#c45c26")
            hover_background Solid("#e07a3d")
            padding (40, 15)
            xminimum 150
    else:
        frame:
            xpos 750 
            ypos 450
            xysize (150, 150)
            background Solid("#00000088")
            add "fog.png" xysize (150, 150)
# ================== 成都线 ==================
label travel_chengdu:
    # 遇到土匪前，背景切换为战斗背景，显示双方立绘
    scene expression "fight_bg_chengdu.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    show player_idle at Transform(xalign=0.1, yalign=0.95, xysize=(300, 400))
    show enemy_idle at Transform(xalign=0.9, yalign=0.95, xysize=(300, 400))
    with dissolve
    
    panda "终于走到成都郊外了，这空气里全是牛油和辣椒的香味！"
    "（突然，草丛里跳出一个满脸胡茬的壮汉，手里挥着一把生锈的菜刀。）"
    bandit "呔！此山是我开，此树是我栽，要想吃美食，留下买路财！"
    panda "大哥，你看我像带钱的样子吗？全身上下只有几根没吃完的竹子。"
    bandit "少废话！没有钱，就把你这身黑白相间的皮毛留下来做件大衣！"
    panda "既然语言沟通不了，那就用武术交流吧！"
    
    # 跳入战斗
    $ current_city = "成都"
    jump fight_start

label win_chengdu:
    "（山贼被你的一套连环熊猫拳打倒在地，大刀也飞了出去。）"
    bandit "哎哟喂……大侠饶命！小人上有八十岁老母，下有三岁小儿，只是饿急了才出来打劫的！"
    panda "哼，看你也是个可怜人。以后别干这行了！"
    "（山贼连滚带爬地跑了）"
    panda "热身完毕，肚子更饿了。前面那条街，好像就是传说中的小吃街！"
    jump enter_chengdu_street

label lose_chengdu:
    bandit "就这点三脚猫的功夫还想闯荡江湖？快滚！"
    panda "哎哟我的老腰……好汉不吃眼前亏，我先撤！"
    jump map_loop

label enter_chengdu_street:
    # 打赢了，才切换回街道背景
    scene expression "street_chengdu.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    "（街道两旁，红灯笼高高挂起，各种叫卖声此起彼伏。）"
    panda "好热闹！这就是我要的烟火气！"
    call screen chengdu_stalls

screen chengdu_stalls():
    add "street_chengdu.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    textbutton "担担面摊" action Jump("stall_dandan") xpos 200 ypos 400 text_size 40
    textbutton "龙抄手摊" action Jump("stall_chaoshou") xpos 600 ypos 400 text_size 40
    if eaten_cd_1 and eaten_cd_2:
        textbutton "前往下一站（西安）" action Jump("unlock_xian") xpos 400 ypos 600 text_size 40 text_color "#ffd700"
    else:
        textbutton "返回地图" action Jump("map_loop") xpos 40 ypos 650 text_size 30

label stall_dandan:
    scene black
    show expression "stall_chengdu_dandan.png" at Transform(fit="contain", xalign=0.5, yalign=0.5)
    show player_idle at Transform(xalign=0.05, yalign=0.95, xysize=(250, 350))    
    "（一家不起眼的小店前，一口大锅正冒着热气，空气中弥漫着浓郁的肉臊香。）"
    vendor "客官，吃点什么？看您这身打扮，是外地来的吧？"
    panda "老板，听闻成都的担担面是一绝，给我来一碗最正宗的！"
    vendor "好嘞！您瞧好了，这面条煮熟捞起，浇上咱秘制的肉臊子，再淋上一勺红彤彤的辣椒油！"
    
    menu:
        "赶紧端上来吧，我都流口水了！":
            panda "这红油的光泽，这扑鼻的香气，简直完美！"
            $ renpy.movie_cutscene("videos/chengdu_dandan.webm")
            panda "太好吃了！老板，这面有什么历史渊源吗？"
            vendor "这担担面啊，相传是早年挑夫挑着扁担沿街叫卖的面食。"
            panda "原来如此，我记下了！"
            $ eaten_cd_1 = True
            hide player_idle
            jump enter_chengdu_street
        "我想学学这红油的做法。":
            vendor "这红油，得用二荆条和朝天椒按比例配比！"
            panda "大师受我一拜！"
            $ renpy.movie_cutscene("videos/chengdu_dandan.webm")
            panda "学到了学到了！"
            $ eaten_cd_1 = True
            hide player_idle
            jump enter_chengdu_street
        "算了，我不吃辣。":
            panda "算了，我不吃辣。"
            hide player_idle
            jump enter_chengdu_street

label stall_chaoshou:
    scene black
    show expression  "stall_chengdu_chaoshou.png" at Transform(fit="contain", xalign=0.5, yalign=0.5)
    show player_idle at Transform(xalign=0.05, yalign=0.95, xysize=(250, 350))    
    "（一位老奶奶正在飞快地包着抄手。）"
    vendor "小伙子，来碗龙抄手不？我刚熬好的老母鸡汤！"
    panda "奶奶，这抄手皮好薄啊！"
    
    menu:
        "奶奶，给我来一碗原汤的！":
            $ renpy.movie_cutscene("videos/chengdu_chaoshou.webm")
            panda "呼噜呼噜……这汤也太好喝了吧！"
            $ eaten_cd_2 = True
            hide player_idle
            jump enter_chengdu_street
        "奶奶，这抄手为什么叫龙抄手啊？":
            vendor "因为寓意“龙凤呈祥”，慢慢就叫开啦。"
            $ renpy.movie_cutscene("videos/chengdu_chaoshou.webm")
            panda "好吃！这是文化啊！"
            $ eaten_cd_2 = True
            hide player_idle
            jump enter_chengdu_street
        "我不饿，我先走了。":
            panda "我不饿，我先走了。"
            hide player_idle
            jump enter_chengdu_street

label unlock_xian:
    panda "成都的美食实在太多了！下一站，西安！"
    $ unlocked_level = 2
    jump map_loop

# ================== 西安线 ==================
label travel_xian:
    scene expression "fight_bg_xian.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    show player_idle at Transform(xalign=0.1, yalign=0.9, xysize=(300, 400))
    show enemy_idle at Transform(xalign=0.9, yalign=0.9, xysize=(300, 400))
    with dissolve     
    panda "哇，这就是西安！古老的城墙，粗犷的西北风。"
    bandit "此路是我开！要想从此过，留下买路钱！"
    panda "大哥，你换个词行不行？"
    bandit "少废话！没钱就把你的熊掌留下！"
    panda "想动我的熊掌？先问问我的拳头答不答应！"
    $ current_city = "西安"
    jump fight_start

label win_xian:
    bandit "好俊的功夫！俺服了！俺这就回老家种地去！"
    panda "这还差不多。对了老乡，这附近的泡馍哪家好吃？"
    bandit "往前走左拐，老马家的泡馍一绝！"
    jump enter_xian_street

label lose_xian:
    bandit "哈哈哈，回去吃竹子吧！"
    panda "哎哟……等我吃饱了再来算账！"
    jump map_loop

label enter_xian_street:
    scene expression "street_xian.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    panda "西北的美食，充满了碳水的快乐！"
    call screen xian_stalls

screen xian_stalls():
    add "street_xian.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    textbutton "羊肉泡馍摊" action Jump("stall_paomo") xpos 200 ypos 400 text_size 40
    textbutton "肉夹馍摊" action Jump("stall_roujiamo") xpos 600 ypos 400 text_size 40
    if eaten_xa_1 and eaten_xa_2:
        textbutton "前往下一站（广州）" action Jump("unlock_guangzhou") xpos 400 ypos 600 text_size 40 text_color "#ffd700"
    else:
        textbutton "返回地图" action Jump("map_loop") xpos 40 ypos 650 text_size 30
label stall_roujiamo:
    scene black
    show expression "stall_xian_roujiamo.png" at Transform(fit="contain", xalign=0.5, yalign=0.5)
    show player_idle at Transform(xalign=0.05, yalign=0.95, xysize=(250, 350))
    
    vendor "刚出炉的白吉馍，夹上炖了一宿的腊汁肉！"
    panda "老板，来个肥瘦相间的，多浇点肉汁！"
    
    menu:
        "老板，为什么叫肉夹馍，明明是馍夹肉啊？":
            vendor "古汉语里是“肉夹于馍”，叫顺口啦。"
            $ renpy.movie_cutscene("videos/xian_roujiamo.webm")
            panda "原来是倒装句！真香！"
            $ eaten_xa_2 = True
            hide player_idle
            jump enter_xian_street
        "给我来个纯瘦的，我怕胖。":
            $ renpy.movie_cutscene("videos/xian_roujiamo.webm")
            panda "唔……肥而不腻，太香了！"
            $ eaten_xa_2 = True
            hide player_idle
            jump enter_xian_street
        "我想吃素的。":
            panda "我想吃素的。"
            hide player_idle
            jump enter_xian_street
label stall_paomo:
    scene black
    show expression "stall_xian_paomo.png" at Transform(fit="contain", xalign=0.5, yalign=0.5)
    show player_idle at Transform(xalign=0.05, yalign=0.95, xysize=(250, 350))
    
    vendor "小伙子，吃泡馍不？咱这汤，熬了整整十二个小时！"
    panda "老板，为什么要自己掰馍啊？"
    vendor "自己掰的馍，更容易吸满汤汁。机器切的没有灵魂！"
    
    menu:
        "那我得好好掰，体验一下灵魂！":
            $ renpy.movie_cutscene("videos/xian_paomo.webm")
            panda "这汤汁浓郁得化不开！"
            $ eaten_xa_1 = True
            hide player_idle
            jump enter_xian_street
        "太麻烦了，你直接切好端上来吧。":
            $ renpy.movie_cutscene("videos/xian_paomo.webm")
            panda "虽然没掰，但这味道依然无敌啊！"
            $ eaten_xa_1 = True
            hide player_idle
            jump enter_xian_street
        "太干了，我想吃点带水的。":
            panda "太干了，我想吃点带水的。"
            hide player_idle
            jump enter_xian_street
label unlock_guangzhou:
    panda "打个嗝都是泡馍味。下一站，广州！"
    $ unlocked_level = 3
    jump map_loop

# ================== 广州线 ==================
label travel_guangzhou:
    scene black
    show expression "fight_bg_guangzhou.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    show player_idle at Transform(xalign=0.1, yalign=0.9, xysize=(300, 400))
    show enemy_idle at Transform(xalign=0.9, yalign=0.9, xysize=(300, 400))
    with dissolve
    panda "广州的天气真暖和。"
    bandit "打劫！把值钱的东西交出来！"
    panda "大哥，这里是内陆，你一个海盗怎么跑到这儿来了？"
    bandit "少废话，交钱！"
    panda "看来今天又得活动活动筋骨了！"
    $ current_city = "广州"
    jump fight_start

label win_guangzhou:
    bandit "大侠好身手！我就是晕船找不到工作才走上这条路的……"
    panda "既然晕船，就去找个正经事做！"
    jump enter_guangzhou_street

label lose_guangzhou:
    bandit "就你这三脚猫功夫，滚！"
    panda "等我先去吃笼虾饺补补血！"
    jump map_loop

label enter_guangzhou_street:
    scene expression "street_guangzhou.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    panda "这里的节奏好慢，大家都在悠闲地喝茶。"
    call screen guangzhou_stalls

screen guangzhou_stalls():
    add "street_guangzhou.png" at Transform(fit="cover", xalign=0.5, yalign=0.5)
    textbutton "虾饺摊" action Jump("stall_xiajiao") xpos 200 ypos 400 text_size 40
    textbutton "肠粉摊" action Jump("stall_changfen") xpos 600 ypos 400 text_size 40
    if eaten_gz_1 and eaten_gz_2:
        textbutton "完成通关！" action Jump("game_clear") xpos 400 ypos 600 text_size 40 text_color "#ffd700"
    else:
        textbutton "返回地图" action Jump("map_loop") xpos 40 ypos 650 text_size 30

label stall_xiajiao:
    scene black
    show expression "stall_guangzhou_xiajiao.png" at Transform(fit="contain", xalign=0.5, yalign=0.5)
    show player_idle at Transform(xalign=0.05, yalign=0.95, xysize=(250, 350))
    vendor "靓仔，饮咩茶啊？来笼虾饺吗？"
    panda "来一笼！我听说虾饺是早茶四大天王之一？"
    
    menu:
        "这褶子捏得像艺术品！":
            $ renpy.movie_cutscene("videos/guangzhou_xiajiao.webm")
            panda "这简直是雕塑啊！"
            $ eaten_gz_1 = True
            hide player_idle
            jump enter_guangzhou_street
        "老板，这虾饺皮是用什么做的？":
            vendor "这叫澄面，烫熟揉出来的！"
            $ renpy.movie_cutscene("videos/guangzhou_xiajiao.webm")
            panda "赞！"
            $ eaten_gz_1 = True
            hide player_idle
            jump enter_guangzhou_street
        "我喝茶就行了。":
            panda "我喝茶就行了。"
            hide player_idle
            jump enter_guangzhou_street

label stall_changfen:
    scene black
    show expression "stall_guangzhou_changfen.png" at Transform(fit="contain", xalign=0.5, yalign=0.5)
    show player_idle at Transform(xalign=0.05, yalign=0.95, xysize=(250, 350))    
    vendor "靓仔，食唔食肠粉啊？加蛋加肉？"
    panda "老板，来份豪华版！"
    
    menu:
        "老板，你这手法行云流水啊！":
            $ renpy.movie_cutscene("videos/guangzhou_changfen.webm")
            panda "滑溜溜的，绝了！"
            $ eaten_gz_2 = True
            hide player_idle
            jump enter_guangzhou_street
        "老板，这米浆是怎么磨的？":
            vendor "陈米浸泡一晚，石磨慢慢磨！"
            $ renpy.movie_cutscene("videos/guangzhou_changfen.webm")
            panda "全是功夫啊！"
            $ eaten_gz_2 = True
            hide player_idle
            jump enter_guangzhou_street
        "我赶时间，下次再吃。":
            panda "我赶时间，下次再吃。"
            hide player_idle
            jump enter_guangzhou_street
label game_clear:
    scene black with dissolve
    "（吃饱喝足的熊猫，摸着圆滚滚的肚子，踏上了归途。）"
    panda "从成都的麻辣，到西安的厚重，再到广州的鲜甜。"
    panda "是时候回去了，我要把这些故事都写下来。"
    
    # 播放你的生成的通关视频！
    $ renpy.movie_cutscene("videos/ending_book.webm")
    
    # 视频播完后，屏幕变黑，显示全剧终
    scene black with dissolve
    $ renpy.pause(1.0, hard=True)
    
    "（回到家乡，熊猫写下了一本厚厚的书。）"
    "（书名就叫——《觅食记》。）"
    "（全剧终，感谢游玩！）"
    
    return
