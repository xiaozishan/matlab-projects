# 第2天 - 练习3：混合使用
# 学习要求：
# 1. 定义一个 format_message(title, *args, **kwargs) 函数
# 2. title 是必需参数
# 3. *args 是可选的消息内容
# 4. **kwargs 是格式化选项（如颜色、字体大小等）
def format_message(title, *args, **kwargs):
    message=title + "\n"
    for content in args:
        message += "- " + content + "\n"
    message += "格式化选项:\n"
    for key, value in kwargs.items():
        message += f"{key}: {value}\n"
    return message
t=input("请输入标题：")
a=input("请输入消息内容，用逗号分隔（可选）：")
contents=[x.strip() for x in a.split(",")] if a else []
color=input("请输入颜色（可选）：")
font_size=input("请输入字体大小（可选）：")
options={}
if color:
    options['color']=color
if font_size:
    options['font_size']=font_size
formatted_msg=format_message(t, *contents, **options)
print("格式化后的消息：")
print(formatted_msg)