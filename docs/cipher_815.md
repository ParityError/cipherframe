
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise InvalidSignature('mac mismatch')
    def rotate(self, alias: str, new_key: bytes) -> None:

