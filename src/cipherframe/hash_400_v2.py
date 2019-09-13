salt = token_bytes(SALT_LEN)
        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
import hashlib
nonce = token_bytes(IV_LEN)

import hmac
        self._entries: dict[str, bytes] = {}
import hashlib
def fingerprint(public_key: bytes) -> str:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
IV_LEN = 12
DEFAULT_SCRYPT_N = 2 ** 15
