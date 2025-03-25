from markitdown import MarkItDown
import os

def main():
    # 提示用户输入文件路径
    file_path = input("请输入要转换的文件路径：")

    # 创建 MarkItDown 实例
    md = MarkItDown(enable_plugins=False)

    try:
        # 调用 convert 方法进行转换
        result = md.convert(file_path)
        
        # 打印转换后的内容
        print("\n转换成功！以下是转换后的内容：")
        print(result.text_content)

        # 生成输出文件名（与输入文件同名，但扩展名为 .md）
        base_name = os.path.splitext(file_path)[0]  # 获取文件名（去掉扩展名）
        output_file = f"{base_name}.md"  # 添加 .md 扩展名

        # 将结果保存到文件
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result.text_content)
        print(f"\n转换后的内容已保存到 {output_file}")

    except Exception as e:
        # 捕获并显示错误信息
        print(f"转换失败：{e}")

if __name__ == "__main__":
    main()