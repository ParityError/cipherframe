tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return compare_digest(a, b)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')
