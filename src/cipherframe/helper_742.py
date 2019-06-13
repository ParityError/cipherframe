    if not compare_digest(actual, expected):
        self._master = master_key
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]
