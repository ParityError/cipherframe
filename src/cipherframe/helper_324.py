
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
    return data[:-n]

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
