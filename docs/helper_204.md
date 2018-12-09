DEFAULT_SCRYPT_N = 2 ** 15

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._master = master_key
with self._lock:
