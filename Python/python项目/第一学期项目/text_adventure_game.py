#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import random
import time
import sys

class TextAdventureGame:
    def __init__(self):
        self.player_name = ""
        self.health = 100
        self.inventory = []
        self.current_scene = "start"
        self.game_over = False
        self.endings_unlocked = []
        
    def clear_screen(self):
        print("\n" * 50)
    
    def type_writer_effect(self, text, delay=0.03):
        """打字机效果显示文本"""
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()
    
    def get_player_choice(self, options):
        """获取玩家选择"""
        while True:
            try:
                choice = input("\n请选择 (输入数字): ").strip()
                if choice.isdigit() and 1 <= int(choice) <= len(options):
                    return int(choice)
                else:
                    print(f"请输入1-{len(options)}之间的数字")
            except KeyboardInterrupt:
                print("\n游戏结束")
                sys.exit(0)
    
    def start_game(self):
        """开始游戏"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("    迷雾森林的冒险")
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("\n欢迎来到这个充满神秘与危险的文字冒险游戏！")
        self.type_writer_effect("你的选择将决定故事的走向和最终的结局...")
        
        self.player_name = input("\n请输入你的名字: ").strip()
        if not self.player_name:
            self.player_name = "勇敢的冒险者"
        
        self.type_writer_effect(f"\n{self.player_name}，你的冒险即将开始！")
        input("\n按回车键继续...")
        
        self.scene_start()
    
    def scene_start(self):
        """起始场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第一章：神秘的森林入口")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}站在一片古老森林的入口处。")
        self.type_writer_effect("雾气缭绕，前方有三条小径：")
        self.type_writer_effect("\n1. 左边的小径 - 阳光透过树叶洒下，看起来相对安全")
        self.type_writer_effect("2. 中间的小径 - 黑暗深邃，传来奇怪的声音")
        self.type_writer_effect("3. 右边的小径 - 有一条小溪，水声潺潺")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            self.scene_sunny_path()
        elif choice == 2:
            self.scene_dark_path()
        else:
            self.scene_stream_path()
    
    def scene_sunny_path(self):
        """阳光小径场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第二章：阳光小径")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}沿着阳光小径前进，周围鸟语花香。")
        self.type_writer_effect("突然，你发现了一个发光的宝箱！")
        
        self.type_writer_effect("\n1. 打开宝箱")
        self.type_writer_effect("2. 继续前进，不理会宝箱")
        self.type_writer_effect("3. 仔细检查周围环境")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            self.inventory.append("神秘宝剑")
            self.type_writer_effect("\n你获得了一把神秘宝剑！攻击力提升了！")
            self.scene_meeting_wizard()
        elif choice == 2:
            self.scene_meeting_wizard()
        else:
            self.type_writer_effect("\n你发现宝箱周围有陷阱的痕迹，小心地绕过了它。")
            self.inventory.append("谨慎")
            self.scene_meeting_wizard()
    
    def scene_dark_path(self):
        """黑暗小径场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第二章：黑暗小径")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}鼓起勇气走进黑暗小径。")
        self.type_writer_effect("突然，一只巨大的怪物出现在你面前！")
        
        if "神秘宝剑" in self.inventory:
            self.type_writer_effect("\n你使用神秘宝剑与怪物战斗！")
            self.type_writer_effect("经过激烈的战斗，你击败了怪物！")
            self.inventory.append("怪物鳞片")
            self.scene_underground_palace()
        else:
            self.type_writer_effect("\n你没有武器，只能选择：")
            self.type_writer_effect("1. 试图逃跑")
            self.type_writer_effect("2. 试图与怪物沟通")
            self.type_writer_effect("3. 躲藏起来")
            
            choice = self.get_player_choice([1, 2, 3])
            
            if choice == 1:
                self.health -= 50
                self.type_writer_effect(f"\n你成功逃脱，但受伤了！剩余生命值：{self.health}")
                if self.health <= 0:
                    self.ending_bad_escape()
                else:
                    self.scene_lost_cave()
            elif choice == 2:
                self.scene_monster_friend()
            else:
                self.scene_hidden_passage()
    
    def scene_stream_path(self):
        """溪流小径场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第二章：溪流小径")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}沿着溪流前进，水质清澈见底。")
        self.type_writer_effect("你发现水中有发光的鱼儿游动。")
        
        self.type_writer_effect("\n1. 试图捕捉发光的鱼")
        self.type_writer_effect("2. 沿着溪流继续前进")
        self.type_writer_effect("3. 喝水补充体力")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            self.inventory.append("发光鱼鳞")
            self.type_writer_effect("\n你获得了神奇的发光鱼鳞！")
            self.scene_waterfall()
        elif choice == 2:
            self.scene_waterfall()
        else:
            self.health = min(100, self.health + 20)
            self.type_writer_effect(f"\n你感到体力恢复了！生命值：{self.health}")
            self.scene_waterfall()
    
    def scene_meeting_wizard(self):
        """遇见巫师场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第三章：神秘的巫师")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}继续前进，遇到了一位神秘的巫师。")
        self.type_writer_effect("巫师看起来很友善，他向你提出了一个任务：")
        self.type_writer_effect("寻找传说中的魔法水晶，拯救这片森林。")
        
        self.type_writer_effect("\n1. 接受任务")
        self.type_writer_effect("2. 询问更多详情")
        self.type_writer_effect("3. 拒绝任务")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            self.inventory.append("巫师的祝福")
            self.scene_crystal_quest()
        elif choice == 2:
            self.type_writer_effect("\n巫师告诉你：魔法水晶在森林深处的古老神殿中，")
            self.type_writer_effect("但那里有强大的守护者。只有勇敢和智慧的人才能获得它。")
            self.inventory.append("巫师的地图")
            self.scene_crystal_quest()
        else:
            self.type_writer_effect("\n巫师失望地摇摇头，给了你一些治疗药水。")
            self.health = min(100, self.health + 30)
            self.scene_random_encounter()
    
    def scene_waterfall(self):
        """瀑布场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第三章：神秘瀑布")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}来到一个美丽的瀑布前。")
        self.type_writer_effect("瀑布后面似乎有一个隐藏的洞穴。")
        
        self.type_writer_effect("\n1. 进入瀑布后的洞穴")
        self.type_writer_effect("2. 在瀑布前休息")
        self.type_writer_effect("3. 寻找其他路径")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            if "发光鱼鳞" in self.inventory:
                self.type_writer_effect("\n发光鱼鳞为你照亮了洞穴！")
                self.scene_hidden_temple()
            else:
                self.health -= 20
                self.type_writer_effect(f"\n洞穴太黑了，你摔倒了！生命值：{self.health}")
                if self.health <= 0:
                    self.ending_bad_fall()
                else:
                    self.scene_hidden_temple()
        elif choice == 2:
            self.health = min(100, self.health + 10)
            self.type_writer_effect(f"\n你感到精神焕发！生命值：{self.health}")
            self.scene_hidden_temple()
        else:
            self.scene_mountain_path()
    
    def scene_crystal_quest(self):
        """水晶任务场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第四章：水晶神殿")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}根据线索来到古老的神殿。")
        self.type_writer_effect("神殿中央有一个发光的水晶，但周围有魔法屏障。")
        
        if "巫师的祝福" in self.inventory:
            self.type_writer_effect("\n巫师的祝福让你能够穿过屏障！")
            self.scene_final_choice()
        else:
            self.type_writer_effect("\n你需要找到解除屏障的方法：")
            self.type_writer_effect("1. 试图强行突破屏障")
            self.type_writer_effect("2. 寻找神殿中的线索")
            self.type_writer_effect("3. 等待时机观察")
            
            choice = self.get_player_choice([1, 2, 3])
            
            if choice == 1:
                self.health -= 60
                self.type_writer_effect(f"\n屏障反噬了你！生命值：{self.health}")
                if self.health <= 0:
                    self.ending_bad_barrier()
                else:
                    self.scene_final_choice()
            elif choice == 2:
                self.inventory.append("古代符文")
                self.type_writer_effect("\n你找到了解除屏障的古代符文！")
                self.scene_final_choice()
            else:
                self.type_writer_effect("\n你观察到屏障每隔一段时间会变弱。")
                self.inventory.append("耐心")
                self.scene_final_choice()
    
    def scene_final_choice(self):
        """最终选择场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("最终章：命运的选择")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}终于来到了传说中的魔法水晶前。")
        self.type_writer_effect("水晶散发着强大的能量，你感受到它的召唤。")
        self.type_writer_effect("但你也意识到，使用水晶的力量会改变你的命运。")
        
        self.type_writer_effect("\n1. 拿起水晶，成为森林的守护者")
        self.type_writer_effect("2. 研究水晶，学习它的秘密")
        self.type_writer_effect("3. 摧毁水晶，防止力量被滥用")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            self.ending_hero()
        elif choice == 2:
            self.ending_scholar()
        else:
            self.ending_destroyer()
    
    def ending_hero(self):
        """英雄结局"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：森林守护者")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}勇敢地拿起水晶，成为了新的森林守护者。")
        self.type_writer_effect("你获得了强大的力量，用它保护着这片土地和所有生灵。")
        self.type_writer_effect("传说中，你的名字将被永远铭记在森林的歌谣中。")
        
        self.endings_unlocked.append("森林守护者")
        self.show_game_stats()
    
    def ending_scholar(self):
        """学者结局"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：智慧学者")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}选择研究水晶的秘密，成为了伟大的学者。")
        self.type_writer_effect("你发现了古代文明的智慧，并将这些知识传播给世人。")
        self.type_writer_effect("虽然没有获得强大的力量，但你的智慧改变了世界。")
        
        self.endings_unlocked.append("智慧学者")
        self.show_game_stats()
    
    def ending_destroyer(self):
        """摧毁者结局"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：力量摧毁者")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}认为水晶的力量太危险，选择摧毁它。")
        self.type_writer_effect("虽然失去了获得力量的机会，但你防止了潜在的灾难。")
        self.type_writer_effect("森林恢复了平静，而你成为了无名英雄。")
        
        self.endings_unlocked.append("力量摧毁者")
        self.show_game_stats()
    
    def ending_bad_escape(self):
        """糟糕结局：逃跑失败"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：不幸的冒险者")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}在逃跑过程中伤势过重，不幸倒在了森林中。")
        self.type_writer_effect("虽然勇敢地尝试了，但这次冒险以失败告终。")
        
        self.endings_unlocked.append("不幸的冒险者")
        self.show_game_stats()
    
    def ending_bad_fall(self):
        """糟糕结局：坠落"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：黑暗中的坠落")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}在黑暗的洞穴中坠落，永远地消失在了深处。")
        self.type_writer_effect("森林依然神秘，等待着下一个勇敢的冒险者。")
        
        self.endings_unlocked.append("黑暗中的坠落")
        self.show_game_stats()
    
    def ending_bad_barrier(self):
        """糟糕结局：屏障反噬"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：力量的代价")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}低估了魔法屏障的力量，被其反噬。")
        self.type_writer_effect("贪婪和冲动导致了这个悲惨的结局。")
        
        self.endings_unlocked.append("力量的代价")
        self.show_game_stats()
    
    # 添加其他场景...
    def scene_underground_palace(self):
        """地下宫殿场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第三章：地下宫殿")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}进入了神秘的地下宫殿。")
        self.type_writer_effect("宫殿中充满了黄金和宝藏，但也有危险的陷阱。")
        
        self.type_writer_effect("\n1. 小心地收集宝藏")
        self.type_writer_effect("2. 寻找宫殿的出口")
        self.type_writer_effect("3. 研究宫殿的壁画")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            self.inventory.append("黄金宝藏")
            self.type_writer_effect("\n你获得了大量宝藏！")
            self.scene_throne_room()
        elif choice == 2:
            self.scene_throne_room()
        else:
            self.inventory.append("古代知识")
            self.type_writer_effect("\n你从壁画中学到了古老的智慧！")
            self.scene_throne_room()
    
    def scene_throne_room(self):
        """王座房间场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第四章：王座房间")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}来到了宫殿的王座房间。")
        self.type_writer_effect("王座上有一个幽灵国王，他向你发起了挑战。")
        
        if "怪物鳞片" in self.inventory:
            self.type_writer_effect("\n怪物鳞片保护了你免受幽灵的伤害！")
            self.scene_final_choice()
        else:
            self.type_writer_effect("\n你必须做出选择：")
            self.type_writer_effect("1. 接受挑战")
            self.type_writer_effect("2. 试图与幽灵谈判")
            self.type_writer_effect("3. 逃离宫殿")
            
            choice = self.get_player_choice([1, 2, 3])
            
            if choice == 1:
                self.health -= 30
                self.type_writer_effect(f"\n经过战斗，你虽然受伤但成功了！生命值：{self.health}")
                self.scene_final_choice()
            elif choice == 2:
                self.inventory.append("幽灵的友谊")
                self.type_writer_effect("\n幽灵国王被你的诚意打动，给了你祝福！")
                self.scene_final_choice()
            else:
                self.ending_bad_escape()
    
    def scene_lost_cave(self):
        """迷失洞穴场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第三章：迷失洞穴")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}逃到了一个神秘的洞穴中。")
        self.type_writer_effect("洞穴中有三条通道，你不知道哪一条能通向出口。")
        
        self.type_writer_effect("\n1. 选择左边的通道")
        self.type_writer_effect("2. 选择中间的通道")
        self.type_writer_effect("3. 选择右边的通道")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == random.randint(1, 3):
            self.type_writer_effect("\n幸运的是，你找到了正确的出口！")
            self.scene_crystal_quest()
        else:
            self.health -= 20
            self.type_writer_effect(f"\n错误的通道让你更加深入了洞穴！生命值：{self.health}")
            if self.health <= 0:
                self.ending_bad_fall()
            else:
                self.scene_crystal_quest()
    
    def scene_monster_friend(self):
        """怪物朋友场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第三章：意想不到的友谊")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}试图与怪物沟通，令人惊讶的是，怪物能够理解你！")
        self.type_writer_effect("原来它是一个被诅咒的王子，需要你的帮助来解除诅咒。")
        
        self.type_writer_effect("\n1. 答应帮助王子")
        self.type_writer_effect("2. 询问更多关于诅咒的信息")
        self.type_writer_effect("3. 委婉地拒绝")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            self.inventory.append("王子的友谊")
            self.type_writer_effect("\n王子感激地给了你一个护身符！")
            self.scene_curse_breaking()
        elif choice == 2:
            self.type_writer_effect("\n王子告诉你诅咒需要魔法水晶才能解除。")
            self.inventory.append("诅咒知识")
            self.scene_curse_breaking()
        else:
            self.type_writer_effect("\n王子虽然失望，但还是为你指明了安全的道路。")
            self.scene_crystal_quest()
    
    def scene_curse_breaking(self):
        """解除诅咒场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第四章：解除诅咒")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}和王子一起寻找解除诅咒的方法。")
        self.type_writer_effect("你们来到了一个古老的祭坛，这里可以进行仪式。")
        
        self.type_writer_effect("\n1. 立即进行仪式")
        self.type_writer_effect("2. 先做准备")
        self.type_writer_effect("3. 寻找其他方法")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            if "王子的友谊" in self.inventory:
                self.type_writer_effect("\n在友谊的力量下，诅咒成功解除了！")
                self.ending_curse_breaker()
            else:
                self.health -= 40
                self.type_writer_effect(f"\n仪式失败了，你受到了反噬！生命值：{self.health}")
                if self.health <= 0:
                    self.ending_bad_curse()
                else:
                    self.ending_curse_breaker()
        elif choice == 2:
            self.type_writer_effect("\n充分的准备让仪式更加成功！")
            self.ending_curse_breaker()
        else:
            self.scene_crystal_quest()
    
    def scene_hidden_passage(self):
        """隐藏通道场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第三章：隐藏的通道")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}发现了一个隐藏的通道。")
        self.type_writer_effect("通道通向一个地下湖，湖中央有一个小岛。")
        
        self.type_writer_effect("\n1. 游向小岛")
        self.type_writer_effect("2. 寻找桥梁或其他过湖的方法")
        self.type_writer_effect("3. 沿着湖岸探索")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            if self.health >= 50:
                self.health -= 20
                self.type_writer_effect(f"\n你成功到达小岛！生命值：{self.health}")
                self.scene_island_shrine()
            else:
                self.type_writer_effect("\n你太虚弱了，无法游到对岸...")
                self.ending_bad_drowning()
        elif choice == 2:
            self.type_writer_effect("\n你找到了一座古老的石桥！")
            self.scene_island_shrine()
        else:
            self.inventory.append("探索精神")
            self.type_writer_effect("\n在湖岸你发现了一些有用的物品！")
            self.scene_island_shrine()
    
    def scene_island_shrine(self):
        """岛屿神社场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第四章：岛屿神社")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}来到了小岛上的古老神社。")
        self.type_writer_effect("神社中有一个沉睡的精灵，它守护着某种秘密。")
        
        self.type_writer_effect("\n1. 唤醒精灵")
        self.type_writer_effect("2. 悄悄地拿取神社中的宝物")
        self.type_writer_effect("3. 礼貌地等待")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            self.inventory.append("精灵的祝福")
            self.type_writer_effect("\n精灵感谢你的唤醒，给了你强大的祝福！")
            self.scene_final_choice()
        elif choice == 2:
            self.health -= 25
            self.type_writer_effect(f"\n你触发了神社的陷阱！生命值：{self.health}")
            if self.health <= 0:
                self.ending_bad_trap()
            else:
                self.scene_final_choice()
        else:
            self.inventory.append("耐心美德")
            self.type_writer_effect("\n精灵醒来后，被你的耐心和礼貌所感动！")
            self.scene_final_choice()
    
    def scene_hidden_temple(self):
        """隐藏神庙场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第四章：隐藏神庙")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}发现了一个隐藏的神庙。")
        self.type_writer_effect("神庙中充满了古老的机关和谜题。")
        
        self.type_writer_effect("\n1. 尝试解开谜题")
        self.type_writer_effect("2. 寻找神庙的地图")
        self.type_writer_effect("3. 小心地探索")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            if "古代符文" in self.inventory or "巫师的地图" in self.inventory:
                self.type_writer_effect("\n你的知识帮助你解开了谜题！")
                self.scene_final_choice()
            else:
                self.health -= 30
                self.type_writer_effect(f"\n错误的答案触发了陷阱！生命值：{self.health}")
                if self.health <= 0:
                    self.ending_bad_trap()
                else:
                    self.scene_final_choice()
        elif choice == 2:
            self.inventory.append("神庙地图")
            self.type_writer_effect("\n你找到了详细的地图，避开所有危险！")
            self.scene_final_choice()
        else:
            self.inventory.append("谨慎探索")
            self.type_writer_effect("\n你的谨慎让你发现了一些隐藏的宝藏！")
            self.scene_final_choice()
    
    def scene_mountain_path(self):
        """山路场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第四章：险峻山路")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}选择了一条险峻的山路。")
        self.type_writer_effect("山路虽然艰难，但风景壮丽，似乎通向某个重要地方。")
        
        self.type_writer_effect("\n1. 继续攀登")
        self.type_writer_effect("2. 在半山腰休息")
        self.type_writer_effect("3. 寻找更安全的路径")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            if self.health >= 60:
                self.health -= 30
                self.type_writer_effect(f"\n艰难的攀登让你筋疲力尽，但终于到达山顶！生命值：{self.health}")
                self.scene_mountain_peak()
            else:
                self.type_writer_effect("\n你太虚弱了，无法继续攀登...")
                self.ending_bad_mountain()
        elif choice == 2:
            self.health = min(100, self.health + 15)
            self.type_writer_effect(f"\n休息让你恢复了体力！生命值：{self.health}")
            self.scene_mountain_peak()
        else:
            self.type_writer_effect("\n你找到了一条相对安全的路径，虽然花费了更多时间。")
            self.scene_mountain_peak()
    
    def scene_mountain_peak(self):
        """山顶场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第五章：山顶神谕")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}到达了山顶，这里有一位古老的神谕者。")
        self.type_writer_effect("神谕者可以预见未来，但需要你付出某种代价。")
        
        self.type_writer_effect("\n1. 接受神谕的指引")
        self.type_writer_effect("2. 询问代价是什么")
        self.type_writer_effect("3. 拒绝神谕，依靠自己")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            self.inventory.append("神谕指引")
            self.type_writer_effect("\n神谕者给了你神秘的指引，但消耗了你部分生命力。")
            self.health -= 20
            self.scene_final_choice()
        elif choice == 2:
            self.type_writer_effect("\n神谕者告诉你代价是你的一段记忆。")
            self.type_writer_effect("你选择保留记忆，依靠自己的智慧。")
            self.inventory.append("坚定意志")
            self.scene_final_choice()
        else:
            self.type_writer_effect("\n神谕者尊重你的选择，给了你一些补给。")
            self.health = min(100, self.health + 25)
            self.scene_final_choice()
    
    def scene_random_encounter(self):
        """随机遭遇场景"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("第三章：意外的遭遇")
        self.type_writer_effect("=" * 50)
        
        encounters = [
            "你遇到了一个迷路的小精灵，它请求你帮助它回家。",
            "你发现了一个受伤的小动物，需要你的治疗。",
            "你遇到了一位商人，他愿意与你交易。",
            "你发现了一个神秘的营地，似乎有人刚刚离开。"
        ]
        
        encounter = random.choice(encounters)
        self.type_writer_effect(f"\n{encounter}")
        
        self.type_writer_effect("\n1. 提供帮助")
        self.type_writer_effect("2. 谨慎地观察")
        self.type_writer_effect("3. 继续前进")
        
        choice = self.get_player_choice([1, 2, 3])
        
        if choice == 1:
            self.inventory.append("善良之心")
            self.type_writer_effect("\n你的善举得到了回报！")
            self.health = min(100, self.health + 10)
            self.scene_crystal_quest()
        elif choice == 2:
            self.inventory.append("谨慎")
            self.type_writer_effect("\n你的谨慎让你避免了潜在的危险。")
            self.scene_crystal_quest()
        else:
            self.scene_crystal_quest()
    
    # 添加更多结局...
    def ending_curse_breaker(self):
        """诅咒解除者结局"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：诅咒解除者")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}成功帮助王子解除了诅咒！")
        self.type_writer_effect("王子恢复原形，成为了王国的统治者。")
        self.type_writer_effect("作为感谢，你被封为王国的大臣，过上了荣耀的生活。")
        
        self.endings_unlocked.append("诅咒解除者")
        self.show_game_stats()
    
    def ending_bad_drowning(self):
        """溺水结局"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：湖底的沉寂")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}在湖中力竭，永远地沉入了湖底。")
        self.type_writer_effect("湖面恢复了平静，仿佛什么都没有发生过。")
        
        self.endings_unlocked.append("湖底的沉寂")
        self.show_game_stats()
    
    def ending_bad_trap(self):
        """陷阱结局"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：古老的陷阱")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}触发了古老的陷阱，成为了神庙的又一个牺牲者。")
        self.type_writer_effect("千年之后，或许会有新的冒险者发现你的骸骨。")
        
        self.endings_unlocked.append("古老的陷阱")
        self.show_game_stats()
    
    def ending_bad_mountain(self):
        """山难结局"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：山难")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}在山中力竭，成为了山脉的一部分。")
        self.type_writer_effect("山风呼啸，似乎在诉说着你的故事。")
        
        self.endings_unlocked.append("山难")
        self.show_game_stats()
    
    def ending_bad_curse(self):
        """诅咒反噬结局"""
        self.clear_screen()
        self.type_writer_effect("=" * 50)
        self.type_writer_effect("结局：诅咒的反噬")
        self.type_writer_effect("=" * 50)
        
        self.type_writer_effect(f"\n{self.player_name}在解除诅咒的过程中被反噬，")
        self.type_writer_effect("不仅没有救王子，自己也成为了诅咒的受害者。")
        
        self.endings_unlocked.append("诅咒的反噬")
        self.show_game_stats()
    
    def show_game_stats(self):
        """显示游戏统计"""
        self.type_writer_effect("\n" + "=" * 50)
        self.type_writer_effect("游戏统计")
        self.type_writer_effect("=" * 50)
        self.type_writer_effect(f"玩家姓名: {self.player_name}")
        self.type_writer_effect(f"最终生命值: {self.health}")
        self.type_writer_effect(f"收集物品: {', '.join(self.inventory) if self.inventory else '无'}")
        self.type_writer_effect(f"解锁结局: {', '.join(self.endings_unlocked)}")
        
        self.type_writer_effect(f"\n总共解锁了 {len(self.endings_unlocked)} 个结局！")
        
        if len(self.endings_unlocked) < 6:
            self.type_writer_effect("\n还有更多结局等待你去发现！")
        
        self.ask_to_restart()
    
    def ask_to_restart(self):
        """询问是否重新开始"""
        while True:
            choice = input("\n是否要重新开始游戏？(y/n): ").strip().lower()
            if choice in ['y', 'yes', '是']:
                self.__init__()
                self.start_game()
                break
            elif choice in ['n', 'no', '否']:
                self.type_writer_effect("\n感谢游玩！再见！")
                sys.exit(0)
            else:
                print("请输入 y 或 n")

def main():
    """主函数"""
    game = TextAdventureGame()
    
    while True:
        try:
            game.start_game()
        except KeyboardInterrupt:
            print("\n\n游戏结束。感谢游玩！")
            break
        except Exception as e:
            print(f"\n游戏出现错误: {e}")
            if input("是否要重新开始？(y/n): ").strip().lower() in ['y', 'yes', '是']:
                continue
            else:
                break

if __name__ == "__main__":
    main()