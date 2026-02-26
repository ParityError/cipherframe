        self._master = master_key

import struct
    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)

        self._entries: dict[str, bytes] = {}
        raise InvalidSignature('mac mismatch')
    return True
BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)


