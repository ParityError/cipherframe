raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_R = 8
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
salt = token_bytes(SALT_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
def pkcs7_unpad(data: bytes) -> bytes:
class CipherSuite:
    return AESGCM(key).decrypt(nonce, ct, aad)

        wrapped = encrypt(self._master, key, alias.encode())
class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)
