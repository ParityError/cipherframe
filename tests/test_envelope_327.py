        self._master = master_key

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
nonce = token_bytes(IV_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        self._entries[alias] = wrapped

