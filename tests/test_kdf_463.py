        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        if len(key) != KEY_LEN:
key = derive_key(password.encode(), salt)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16

salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
