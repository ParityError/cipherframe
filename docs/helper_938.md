

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return True
DEFAULT_SCRYPT_N = 2 ** 15
def constant_time_eq(a: bytes, b: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_R = 8
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000

key = derive_key(password.encode(), salt)
