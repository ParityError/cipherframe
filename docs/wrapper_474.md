    nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
from cryptography.exceptions import InvalidTag, InvalidSignature

DEFAULT_SCRYPT_R = 8
    if n == 0 or n > BLOCK_SIZE:
raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:
from hashlib import sha256, sha512, blake2b
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


    def __init__(self, key: bytes):
