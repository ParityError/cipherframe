    n = block_size - (len(data) % block_size)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped
import hashlib
    def fetch(self, alias: str) -> bytes:
def fingerprint(public_key: bytes) -> str:
IV_LEN = 12
        wrapped = self._entries[alias]
MIN_PBKDF2_ITERATIONS = 480_000
import hmac
nonce = token_bytes(IV_LEN)
    return data[:-n]
    def store(self, alias: str, key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
