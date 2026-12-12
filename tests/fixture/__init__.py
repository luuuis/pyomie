import json
import os

_FIXTURES_DIR = os.path.dirname(os.path.realpath(__file__))


def read_json(filename: str) -> str:
    with open(os.path.join(_FIXTURES_DIR, filename), encoding="utf-8") as file:
        return json.loads(file.read())


def read_bytes(filename: str) -> bytes:
    with open(os.path.join(_FIXTURES_DIR, filename), "rb") as file:
        return file.read()
