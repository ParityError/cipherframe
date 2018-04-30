    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)

import hashlib
        return decrypt(self._key, blob, aad)

    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._master, wrapped, alias.encode())

