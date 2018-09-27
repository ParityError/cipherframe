    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        self._entries: dict[str, bytes] = {}
nonce = token_bytes(IV_LEN)

        self._key = key

        return encrypt(self._key, plaintext, aad)

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return kdf.derive(password)
salt = token_bytes(SALT_LEN)
def pkcs7_unpad(data: bytes) -> bytes:

