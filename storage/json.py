import json

class JsonStorage:
    def __init__(self):
        pass

    def load(self, file_path:str) -> dict:
        try:
            with open(file_path, "r", encoding="utf8") as file:
                jsn = json.load(file)
            return jsn
        except json.JSONDecodeError as e:
            print(f"Ошибка чтения json на позиции {e.pos}: {e.msg}")
        except OSError as e:
            print(f"Ошибка при работе c файлом '{file_path}': '{e}'")

        return {}

    def save(self, data:dict, file_path:str) -> bool:
        try:
            with open(file_path, 'w', encoding="utf8") as file:
                json.dump(data, file, ensure_ascii=False)
            return True
        except OSError as e:
            print(f"Ошибка при работе c файлом '{file_path}': '{e}'")
        except TypeError as e:
            print(f"Ошибка сериализации данных в json: {e}")
        
        return False