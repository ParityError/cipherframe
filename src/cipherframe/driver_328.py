class KeyStore:


    def __init__(self, master_key: bytes):
from secrets import token_bytes, compare_digest
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_R = 8
    return data + bytes([n]) * n
tag = hmac_sha256(mac_key, ciphertext)
tag = hmac_sha256(mac_key, ciphertext)
    return True
raise InvalidTag('authentication failed')
TAG_LEN = 16
BLOCK_SIZE = 16
