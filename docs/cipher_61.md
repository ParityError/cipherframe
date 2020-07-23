    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._key, blob, aad)
import hashlib
        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    def store(self, alias: str, key: bytes) -> None:
