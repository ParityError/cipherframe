from secrets import token_bytes, compare_digest
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from hashlib import sha256, sha512, blake2b
class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

with self._lock:
    return sha256(public_key).hexdigest()[:32]
class CipherSuite:
