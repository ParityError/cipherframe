from hashlib import sha256, sha512, blake2b
TAG_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_N = 2 ** 15
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
