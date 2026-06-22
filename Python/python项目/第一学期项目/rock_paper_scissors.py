import random

def get_computer_choice():
    """随机生成电脑的选择"""
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)

def determine_winner(player_choice, computer_choice):
    """确定单局游戏的胜者"""
    if player_choice == computer_choice:
        return 'tie'
    elif (player_choice == 'rock' and computer_choice == 'scissors') or \
         (player_choice == 'paper' and computer_choice == 'rock') or \
         (player_choice == 'scissors' and computer_choice == 'paper'):
        return 'player'
    else:
        return 'computer'

def play_best_of_three():
    """执行三局两胜制的游戏"""
    player_wins = 0
    computer_wins = 0
    ties = 0
    
    print("欢迎来到石头剪刀布游戏！采用三局两胜制。")
    
    while player_wins < 2 and computer_wins < 2:
        print(f"\n当前比分 - 玩家: {player_wins}, 电脑: {computer_wins}, 平局: {ties}")
        player_choice = input("请选择: 石头(rock), 布(paper), 剪刀(scissors) (或输入'quit'退出): ").lower()
        
        if player_choice == 'quit':
            print("游戏结束。")
            return
        
        if player_choice not in ['rock', 'paper', 'scissors']:
            print("无效选择，请重新选择。")
            continue
        
        computer_choice = get_computer_choice()
        print(f"电脑选择: {computer_choice}")
        
        result = determine_winner(player_choice, computer_choice)
        
        if result == 'player':
            player_wins += 1
            print("你赢了这局！")
        elif result == 'computer':
            computer_wins += 1
            print("电脑赢了这局！")
        else:
            ties += 1
            print("平局！")
    
    # 游戏结束，宣布最终结果
    print("\n游戏结束！")
    print(f"最终比分 - 玩家: {player_wins}, 电脑: {computer_wins}, 平局: {ties}")
    if player_wins == 2:
        print("恭喜你，获得了最终胜利！")
    else:
        print("电脑获得了最终胜利，再接再厉！")

def main():
    """主函数，控制游戏流程"""
    while True:
        play_best_of_three()
        
        play_again = input("\n是否再来一局？(y/n): ").lower()
        if play_again != 'y' and play_again != 'yes':
            print("谢谢游戏，再见！")
            break

if __name__ == "__main__":
    main()
