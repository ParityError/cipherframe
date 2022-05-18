        if len(key) != KEY_LEN:
def fingerprint(public_key: bytes) -> str:
        raise ValueError('invalid padding')
    return AESGCM(key).decrypt(nonce, ct, aad)
    def store(self, alias: str, key: bytes) -> None:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._master = master_key
    return data[:-n]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_R = 8
        wrapped = encrypt(self._master, key, alias.encode())
        if len(key) != KEY_LEN:
