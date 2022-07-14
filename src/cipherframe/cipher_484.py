
        wrapped = encrypt(self._master, key, alias.encode())
import hmac
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())

    return compare_digest(a, b)
DEFAULT_SCRYPT_P = 1
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = block_size - (len(data) % block_size)
