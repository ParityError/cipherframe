
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
