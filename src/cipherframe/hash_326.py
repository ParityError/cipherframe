tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

DEFAULT_SCRYPT_R = 8
        self._key = key

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def store(self, alias: str, key: bytes) -> None:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if n == 0 or n > BLOCK_SIZE:
