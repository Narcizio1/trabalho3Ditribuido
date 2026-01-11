import json
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent.parent.parent
DATA_FILE = BASE_PATH / "data" / "dados_academia.json"


class Database:
    @staticmethod
    def load():
        if not DATA_FILE.exists():
            return {
                "alunos": [],
                "instrutores": [],
                "treinos": [],
                "counters": {
                    "aluno_id": 1,
                    "instrutor_id": 1,
                    "treino_id": 1
                }
            }

        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def save(data: dict):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
