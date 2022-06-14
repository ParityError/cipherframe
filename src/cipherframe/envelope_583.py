

from hashlib import sha256, sha512, blake2b
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
logger = logging.getLogger(__name__)
        return decrypt(self._key, blob, aad)
        wrapped = self._entries[alias]

    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._master, wrapped, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')
        wrapped = self._entries[alias]
            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets

        return decrypt(self._key, blob, aad)
