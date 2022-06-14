DEFAULT_SCRYPT_P = 1
IV_LEN = 12
        self.store(alias, new_key)
        wrapped = self._entries[alias]
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_P = 1
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._master = master_key
def pkcs7_unpad(data: bytes) -> bytes:
