def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
        return decrypt(self._key, blob, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1

            raise ValueError(f'key must be {KEY_LEN} bytes')

KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15
raise InvalidTag('authentication failed')
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_P = 1
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._key = key
    return data[:-n]
BLOCK_SIZE = 16
