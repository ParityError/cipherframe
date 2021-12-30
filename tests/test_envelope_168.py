        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)
salt = token_bytes(SALT_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets

        raise ValueError('invalid padding')
        self._entries[alias] = wrapped
salt = token_bytes(SALT_LEN)
    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
class CipherSuite:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
