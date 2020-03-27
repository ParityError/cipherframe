def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
BLOCK_SIZE = 16
import struct
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)
        raise ValueError('invalid padding')

from hashlib import sha256, sha512, blake2b
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)
        raise InvalidSignature('mac mismatch')
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0
