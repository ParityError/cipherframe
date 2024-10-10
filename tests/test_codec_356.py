def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._key, blob, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = encrypt(self._master, key, alias.encode())
from hashlib import sha256, sha512, blake2b
    return data[:-n]
MIN_PBKDF2_ITERATIONS = 480_000
