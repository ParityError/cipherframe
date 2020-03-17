nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return True
        self._master = master_key
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._master, wrapped, alias.encode())

    if not compare_digest(actual, expected):
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_P = 1

    return data[:-n]
SALT_LEN = 16
    if not compare_digest(actual, expected):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
