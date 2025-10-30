import json
import bcrypt
from backend.app.core.config import settings


class HashPassword:
    def hash_password(self, password: str) -> str:
        """Хеширует пароль"""
        salt = bcrypt.gensalt(rounds=12)
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Проверяет пароль"""
        try:
            return bcrypt.checkpw(
                plain_password.encode('utf-8'),
                hashed_password.encode('utf-8')
            )
        except Exception:
            return False

class WorkWithJson:
    def get_data_from_json(self, path: str = None):
        try:
            with open(f'{path}', 'r', encoding='utf-8') as file:
                data = json.load(file)
            return data
        except Exception as e:
            print(f"[ERROR] Ошибка получения данных {e}")
            return None

    def set_data_to_json(self, path: str, data: dict):
        try:
            if data is None:
                return None

            with open(f'{path}', 'w', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            return 0
        except Exception as e:
            print(f"[ERROR] Ошибка добавления данных {e}")
            return None

    def replace_data_to_json(self, path: str = None, id_data: int = None, new_data: dict = None):
        try:
            if path is None or id_data is None or new_data is None:
                return None

            data = self.get_data_from_json(path)
            data[id_data] = new_data
            return 0
        except Exception as e:
            print(f"[ERROR] Ошибка замены данных {e}")
            return None

    def delete_data_to_json(self, path: str = None, id_data: int = None):
        try:
            if path is None or id_data is None:
                return None

            data = self.get_data_from_json(path=path)
            del data[id_data]
            self.set_data_to_json(path=path, data=data)

            return 0
        except Exception as e:
            print(f"[ERROR] Ошибка удаления данных {e}")
            return None

json_worker = WorkWithJson()
hash_pw = HashPassword()

def get_user_data(session_id, session):
    if session_id is None:
        return None

    for ses in session:
        if session_id == ses["token"]:
            data = json_worker.get_data_from_json(path=settings.BASE_DIR / "data/user.json")
            for user_id_data in data:
                if user_id_data["username"] == ses["user"]:
                    return settings.BASE_DIR / f"data/user_books/{user_id_data["book"]}.json"
    return None


