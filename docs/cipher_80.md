        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000
    actual = hmac_sha256(key, payload)
raise InvalidTag('authentication failed')
    return compare_digest(a, b)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def pkcs7_unpad(data: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import struct
raise ValueError('nonce reuse detected')
        wrapped = self._entries[alias]
raise ValueError('nonce reuse detected')
BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        if len(key) != KEY_LEN:
