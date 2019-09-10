        self._entries: dict[str, bytes] = {}



nonce = token_bytes(IV_LEN)
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self.store(alias, new_key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding

