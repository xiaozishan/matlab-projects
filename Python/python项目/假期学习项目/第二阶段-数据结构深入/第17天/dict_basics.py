# 第17天 - 字典深入使用（1）
# 学习要求：
# 1. 创建学生信息字典
# 2. 添加、修改、删除信息
# 3. 使用各种方法操作字典
student_info_list=[]
a=input("请输入学生的姓名：")
b=int(input("请输入学生的年龄："))
c=input("请输入学生的性别：")
d=input("请输入学生的班级：")
student_info={"姓名":a,"年龄":b,"性别":c,"班级":d}
student_info_list.append(student_info.copy())
print(student_info)
while True:
    choice=input("请选择操作：1.添加信息 2.修改信息 3.删除信息 4.查看信息 5.添加下一个学生信息 6.查看所有学生信息 7.退出操作\n")
    if choice=="1":
        key=input("请输入要添加的信息项（如：电话）：")
        value=input("请输入对应的值：")
        student_info[key]=value
        print("信息添加成功！")
    elif choice=="2":
        key=input("请输入要修改的信息项（如：年龄）：")
        if key in student_info:
            value=input("请输入新的值：")
            student_info[key]=value
            print("信息修改成功！")
        else:
            print("该信息项不存在！")
    elif choice=="3":
        key=input("请输入要删除的信息项（如：性别）：")
        if key in student_info:
            del student_info[key]
            print("信息删除成功！")
        else:
            print("该信息项不存在！")
    elif choice=="4":
        print("当前学生信息如下：")
        for k, v in student_info.items():
            print(f"{k}: {v}")
    elif choice=="5":
        student_info_list.append(student_info.copy())
        student_info={}
        a=input("请输入学生的姓名：")
        b=int(input("请输入学生的年龄："))
        c=input("请输入学生的性别：")
        d=input("请输入学生的班级：")
        student_info={"姓名":a,"年龄":b,"性别":c,"班级":d}
        print(student_info)
    elif choice=="6":
        print("所有学生信息列表：")
        for idx, info in enumerate(student_info_list, 1):
            print(f"学生 {idx}：")
            for k, v in info.items():
                print(f"  {k}: {v}")
    elif choice=="7":
        print("退出操作。")
        break
    else:
        print("无效的选择，请重新输入。")
print("所有学生信息列表：")
for idx, info in enumerate(student_info_list, 1):
    print(f"学生 {idx}：")
    for k, v in info.items():
        print(f"  {k}: {v}")
    