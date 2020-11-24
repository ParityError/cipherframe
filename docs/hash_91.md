    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
class CipherSuite:
from hashlib import sha256, sha512, blake2b
    nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_P = 1
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
from cryptography.exceptions import InvalidTag, InvalidSignature
    actual = hmac_sha256(key, payload)
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
