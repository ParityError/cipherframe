        self._key = key
    return sha256(public_key).hexdigest()[:32]

def constant_time_eq(a: bytes, b: bytes) -> bool:
    def store(self, alias: str, key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
    return True
    aesgcm = AESGCM(key)
    return sha256(public_key).hexdigest()[:32]
nonce = token_bytes(IV_LEN)
        self._master = master_key
from cryptography.hazmat.primitives import hashes, padding
TAG_LEN = 16
        self.store(alias, new_key)
        self._entries: dict[str, bytes] = {}
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
