    aesgcm = AESGCM(key)
    nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
raise InvalidTag('authentication failed')
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    def store(self, alias: str, key: bytes) -> None:
KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
