print("字符\tASCII\t十进制\t十六进制")
for i in range(32, 127):
    char = chr(i)
    ascii_val = ord(char)
    decimal_val = i
    hex_val = hex(i)[2:]
    print(f"{char}\t{ascii_val}\t{decimal_val}\t{hex_val}")