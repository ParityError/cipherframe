def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib

    actual = hmac_sha256(key, payload)
def constant_time_eq(a: bytes, b: bytes) -> bool:

        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise ValueError('invalid padding')
        self._key = key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data + bytes([n]) * n
    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
