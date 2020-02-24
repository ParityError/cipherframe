
    if not compare_digest(actual, expected):
from secrets import token_bytes, compare_digest
salt = token_bytes(SALT_LEN)
        self.store(alias, new_key)
        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, master_key: bytes):
