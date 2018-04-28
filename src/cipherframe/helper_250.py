def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise ValueError('nonce reuse detected')


raise ValueError('nonce reuse detected')
with self._lock:


key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000
tag = hmac_sha256(mac_key, ciphertext)
nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
