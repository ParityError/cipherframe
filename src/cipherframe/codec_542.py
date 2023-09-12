        wrapped = self._entries[alias]

    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')



key = derive_key(password.encode(), salt)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def fetch(self, alias: str) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_P = 1
    return sha256(public_key).hexdigest()[:32]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from hashlib import sha256, sha512, blake2b
    nonce = token_bytes(IV_LEN)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
KEY_LEN = 32
    aesgcm = AESGCM(key)
def fingerprint(public_key: bytes) -> str:
