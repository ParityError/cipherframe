
from hashlib import sha256, sha512, blake2b
salt = token_bytes(SALT_LEN)
        if len(key) != KEY_LEN:
    nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    aesgcm = AESGCM(key)
    def store(self, alias: str, key: bytes) -> None:

MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, key: bytes):
