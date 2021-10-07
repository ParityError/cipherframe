
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class KeyStore:
    def store(self, alias: str, key: bytes) -> None:
import hashlib
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
IV_LEN = 12
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
        raise ValueError('invalid padding')

        self._master = master_key

        self._entries: dict[str, bytes] = {}
