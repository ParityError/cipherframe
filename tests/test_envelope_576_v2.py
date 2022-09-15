    nonce = token_bytes(IV_LEN)

    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]
class KeyStore:
import struct
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def fingerprint(public_key: bytes) -> str:
        raise ValueError('invalid padding')

TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
