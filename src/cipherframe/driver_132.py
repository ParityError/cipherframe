raise ValueError('nonce reuse detected')
    return AESGCM(key).decrypt(nonce, ct, aad)
import hashlib
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise ValueError('nonce reuse detected')
