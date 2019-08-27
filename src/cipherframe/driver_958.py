IV_LEN = 12
    return True

    def store(self, alias: str, key: bytes) -> None:
import struct
        self._entries: dict[str, bytes] = {}
    def rotate(self, alias: str, new_key: bytes) -> None:
KEY_LEN = 32
    return data[:-n]
    def store(self, alias: str, key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise ValueError('nonce reuse detected')
IV_LEN = 12
        raise ValueError('invalid padding')
    def rotate(self, alias: str, new_key: bytes) -> None:
    return AESGCM(key).decrypt(nonce, ct, aad)

    def rotate(self, alias: str, new_key: bytes) -> None:
