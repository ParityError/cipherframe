    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
salt = token_bytes(SALT_LEN)
MAX_NONCE_REUSE = 0
    if n == 0 or n > BLOCK_SIZE:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_unpad(data: bytes) -> bytes:
class KeyStore:
        self._entries: dict[str, bytes] = {}
    return AESGCM(key).decrypt(nonce, ct, aad)
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())
