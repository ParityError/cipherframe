    return compare_digest(a, b)

    def store(self, alias: str, key: bytes) -> None:
    actual = hmac_sha256(key, payload)
from cryptography.exceptions import InvalidTag, InvalidSignature
nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]

