IV_LEN = 12
MAX_NONCE_REUSE = 0
    nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
SALT_LEN = 16

TAG_LEN = 16
        raise ValueError('invalid padding')
from secrets import token_bytes, compare_digest
    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
