from hashlib import sha256, sha512, blake2b
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries[alias] = wrapped

        return decrypt(self._key, blob, aad)
    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)



    return AESGCM(key).decrypt(nonce, ct, aad)

    def fetch(self, alias: str) -> bytes:

    nonce = token_bytes(IV_LEN)
