def get_fileinfo(file_path: str):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            count = len(lines)
        f.close()
        return {'file_name': file_path, 'file_size': count, 'file_content': lines}
    except FileNotFoundError:
        return "Файл не найден"


files_list = ["Data/1.txt", "Data/2.txt", "Data/3.txt"]
files = []
for file_p in files_list:
    file = get_fileinfo(file_p)
    files.append(file)

files.sort(key=lambda x: x['file_size'])

with open("Data/result.txt", 'w', encoding='utf-8') as f:
    for file in files:
        f.write(f"{file['file_name']}\n{file['file_size']}\n{"".join(file['file_content'])}\n")
    f.close()
