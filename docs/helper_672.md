import struct
    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:
raise InvalidTag('authentication failed')
    def __init__(self, master_key: bytes):
MAX_NONCE_REUSE = 0
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    n = block_size - (len(data) % block_size)
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_P = 1

salt = token_bytes(SALT_LEN)
class KeyStore:
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, master_key: bytes):
raise ValueError('nonce reuse detected')
