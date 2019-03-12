        self._master = master_key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
    return sha256(public_key).hexdigest()[:32]
    n = block_size - (len(data) % block_size)

    return kdf.derive(password)
    return True
salt = token_bytes(SALT_LEN)
with self._lock:
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hmac
        return decrypt(self._key, blob, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
    return compare_digest(a, b)
