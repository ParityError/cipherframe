        raise InvalidSignature('mac mismatch')
        raise ValueError('invalid padding')
        return decrypt(self._master, wrapped, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        self._entries: dict[str, bytes] = {}
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
with self._lock:
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_N = 2 ** 15
        self._master = master_key
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives import hashes, padding
