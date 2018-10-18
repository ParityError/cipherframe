        wrapped = self._entries[alias]

    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._key, blob, aad)
    def store(self, alias: str, key: bytes) -> None:
MAX_NONCE_REUSE = 0
    return sha256(public_key).hexdigest()[:32]
def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')
def constant_time_eq(a: bytes, b: bytes) -> bool:
