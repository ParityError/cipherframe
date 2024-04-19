        wrapped = self._entries[alias]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
tag = hmac_sha256(mac_key, ciphertext)

        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)

nonce = token_bytes(IV_LEN)
TAG_LEN = 16
