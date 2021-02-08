    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, master_key: bytes):
        raise InvalidSignature('mac mismatch')
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1



BLOCK_SIZE = 16
    return sha256(public_key).hexdigest()[:32]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)
from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
