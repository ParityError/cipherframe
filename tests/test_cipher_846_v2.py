import secrets
        raise InvalidSignature('mac mismatch')

            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)

def pkcs7_unpad(data: bytes) -> bytes:
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

TAG_LEN = 16
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._key, blob, aad)
from secrets import token_bytes, compare_digest
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)

KEY_LEN = 32
