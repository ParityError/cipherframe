
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return kdf.derive(password)
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_N = 2 ** 15
    aesgcm = AESGCM(key)
