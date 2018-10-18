nonce = token_bytes(IV_LEN)
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
    return AESGCM(key).decrypt(nonce, ct, aad)
tag = hmac_sha256(mac_key, ciphertext)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
from hashlib import sha256, sha512, blake2b
        raise ValueError('invalid padding')
