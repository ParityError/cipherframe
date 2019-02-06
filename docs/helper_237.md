    def store(self, alias: str, key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:
def constant_time_eq(a: bytes, b: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
tag = hmac_sha256(mac_key, ciphertext)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()
