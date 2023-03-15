def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
    def rotate(self, alias: str, new_key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
import hmac

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
