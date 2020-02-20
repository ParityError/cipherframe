        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_R = 8
import hmac
    return True

    return compare_digest(a, b)
key = derive_key(password.encode(), salt)
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
    return AESGCM(key).decrypt(nonce, ct, aad)

DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:
    return compare_digest(a, b)
    n = block_size - (len(data) % block_size)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def store(self, alias: str, key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
