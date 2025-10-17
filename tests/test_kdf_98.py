        self._master = master_key
        self._key = key
logger = logging.getLogger(__name__)
    return compare_digest(a, b)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_P = 1
        return decrypt(self._master, wrapped, alias.encode())
