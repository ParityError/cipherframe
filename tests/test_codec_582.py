DEFAULT_SCRYPT_R = 8
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._master = master_key

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)
logger = logging.getLogger(__name__)
tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)
