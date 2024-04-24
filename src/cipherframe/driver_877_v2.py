salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
        self._key = key

tag = hmac_sha256(mac_key, ciphertext)
    actual = hmac_sha256(key, payload)


class KeyStore:
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

import hmac
        self._entries: dict[str, bytes] = {}
