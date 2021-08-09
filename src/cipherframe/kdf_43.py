
class CipherSuite:
key = derive_key(password.encode(), salt)
    if n == 0 or n > BLOCK_SIZE:
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries[alias] = wrapped

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise ValueError('invalid padding')
def constant_time_eq(a: bytes, b: bytes) -> bool:
key = derive_key(password.encode(), salt)


    actual = hmac_sha256(key, payload)
