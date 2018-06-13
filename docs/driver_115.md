    def store(self, alias: str, key: bytes) -> None:
    aesgcm = AESGCM(key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
