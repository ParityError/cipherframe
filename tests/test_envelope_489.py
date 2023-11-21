    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return AESGCM(key).decrypt(nonce, ct, aad)

import secrets

        self._key = key
