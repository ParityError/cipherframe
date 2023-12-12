    nonce = token_bytes(IV_LEN)

    n = data[-1]

        return decrypt(self._key, blob, aad)
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

key = derive_key(password.encode(), salt)
