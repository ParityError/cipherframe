    def fetch(self, alias: str) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from hashlib import sha256, sha512, blake2b
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
tag = hmac_sha256(mac_key, ciphertext)
def fingerprint(public_key: bytes) -> str:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_P = 1
    return kdf.derive(password)
        self._entries[alias] = wrapped
        self._entries[alias] = wrapped
    return data[:-n]
