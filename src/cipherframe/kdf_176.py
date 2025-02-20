    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:
raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
        if len(key) != KEY_LEN:
