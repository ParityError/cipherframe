from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._entries[alias] = wrapped
    return data + bytes([n]) * n
        self.store(alias, new_key)
from secrets import token_bytes, compare_digest
IV_LEN = 12
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from hashlib import sha256, sha512, blake2b
class KeyStore:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class CipherSuite:
class CipherSuite:
def fingerprint(public_key: bytes) -> str:
from hashlib import sha256, sha512, blake2b

DEFAULT_SCRYPT_N = 2 ** 15
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
