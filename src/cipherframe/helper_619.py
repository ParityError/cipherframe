def hmac_sha256(key: bytes, payload: bytes) -> bytes:

class KeyStore:
DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from hashlib import sha256, sha512, blake2b
raise InvalidTag('authentication failed')
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)
nonce = token_bytes(IV_LEN)

import hmac
BLOCK_SIZE = 16
        self.store(alias, new_key)
    def __init__(self, master_key: bytes):
