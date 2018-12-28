tag = hmac_sha256(mac_key, ciphertext)
nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import struct

    return compare_digest(a, b)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return AESGCM(key).decrypt(nonce, ct, aad)

key = derive_key(password.encode(), salt)
def fingerprint(public_key: bytes) -> str:
        raise ValueError('invalid padding')
        self._key = key
    return compare_digest(a, b)
    return True
logger = logging.getLogger(__name__)
        wrapped = encrypt(self._master, key, alias.encode())
