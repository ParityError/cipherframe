def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)
raise InvalidTag('authentication failed')
