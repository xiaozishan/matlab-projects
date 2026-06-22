list_a = [9, 34, 7, 26, 20, 16, 24, 149, 40, 41]
def main():
    try:
        k=int(input("请输入一个整数："))
    except ValueError:
        print("输入错误，请输入整数！")
        return
    found=False
    position=-1
    conpare_count=0
    print("开始查找...")
    for index, value in enumerate(list_a):
        conpare_count+=1
        if value==k:
            found=True
            position=index
            break
    print("\n查找结果：")
    if found:
        print(f"找到整数{k}，位置在列表中索引为{position}处。")
    else:
        print(f"列表中没有找到整数{k}。")
    print(f"比较次数：{conpare_count}")
if __name__=="__main__":
    main()