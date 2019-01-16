def hmac_sha256(key: bytes, payload: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0

    n = data[-1]
    def rotate(self, alias: str, new_key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hmac
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import struct
class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_unpad(data: bytes) -> bytes:
        self.store(alias, new_key)
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
