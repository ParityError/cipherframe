import secrets


    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
from secrets import token_bytes, compare_digest
