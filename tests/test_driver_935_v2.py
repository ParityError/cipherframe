            raise ValueError(f'key must be {KEY_LEN} bytes')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._entries[alias] = wrapped
logger = logging.getLogger(__name__)
    aesgcm = AESGCM(key)

        raise ValueError('invalid padding')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12
key = derive_key(password.encode(), salt)
