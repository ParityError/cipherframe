def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hashlib
from cryptography.exceptions import InvalidTag, InvalidSignature
        return encrypt(self._key, plaintext, aad)


    return hmac.new(key, payload, hashlib.sha256).digest()
    return data + bytes([n]) * n

        raise InvalidSignature('mac mismatch')
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data[:-n]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
