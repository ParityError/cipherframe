class CipherSuite:
DEFAULT_SCRYPT_R = 8


    if not compare_digest(actual, expected):
BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)

tag = hmac_sha256(mac_key, ciphertext)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = self._entries[alias]
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
