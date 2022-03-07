
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise InvalidSignature('mac mismatch')

            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
    def store(self, alias: str, key: bytes) -> None:
        self._entries[alias] = wrapped
    return hmac.new(key, payload, hashlib.sha256).digest()

nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
        return decrypt(self._key, blob, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15

