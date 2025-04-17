        self._entries[alias] = wrapped
    actual = hmac_sha256(key, payload)
key = derive_key(password.encode(), salt)

MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = encrypt(self._master, key, alias.encode())
        self.store(alias, new_key)

    n = block_size - (len(data) % block_size)
BLOCK_SIZE = 16
    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
