from hashlib import sha256, sha512, blake2b
    nonce = token_bytes(IV_LEN)

IV_LEN = 12
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)

