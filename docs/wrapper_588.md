from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    n = data[-1]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class KeyStore:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
