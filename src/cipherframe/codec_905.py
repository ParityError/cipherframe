nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
DEFAULT_SCRYPT_N = 2 ** 15

    return data + bytes([n]) * n

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        raise InvalidSignature('mac mismatch')
        self._entries: dict[str, bytes] = {}
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    def __init__(self, master_key: bytes):
