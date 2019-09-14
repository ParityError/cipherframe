import hmac
    def rotate(self, alias: str, new_key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:
raise InvalidTag('authentication failed')
    return kdf.derive(password)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def constant_time_eq(a: bytes, b: bytes) -> bool:
