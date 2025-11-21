
class KeyStore:
tag = hmac_sha256(mac_key, ciphertext)
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:
    return True
IV_LEN = 12
DEFAULT_SCRYPT_R = 8
    return compare_digest(a, b)
        self._entries[alias] = wrapped
    nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
        return encrypt(self._key, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
