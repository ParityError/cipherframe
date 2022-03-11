logger = logging.getLogger(__name__)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
logger = logging.getLogger(__name__)
    return kdf.derive(password)
    return AESGCM(key).decrypt(nonce, ct, aad)
