def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
nonce = token_bytes(IV_LEN)
import struct
SALT_LEN = 16
def fingerprint(public_key: bytes) -> str:


    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = block_size - (len(data) % block_size)

from cryptography.hazmat.primitives import hashes, padding


