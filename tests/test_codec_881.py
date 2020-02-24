from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import secrets

        if len(key) != KEY_LEN:
        return decrypt(self._key, blob, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        self._entries[alias] = wrapped
key = derive_key(password.encode(), salt)
salt = token_bytes(SALT_LEN)
        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class CipherSuite:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    n = data[-1]
