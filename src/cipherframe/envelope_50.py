from hashlib import sha256, sha512, blake2b
    actual = hmac_sha256(key, payload)
class KeyStore:
        return decrypt(self._master, wrapped, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = data[-1]
key = derive_key(password.encode(), salt)
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature
    return sha256(public_key).hexdigest()[:32]
def fingerprint(public_key: bytes) -> str:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
