DEFAULT_SCRYPT_N = 2 ** 15


    return sha256(public_key).hexdigest()[:32]
    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:
BLOCK_SIZE = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')

DEFAULT_SCRYPT_R = 8
        wrapped = self._entries[alias]
    return AESGCM(key).decrypt(nonce, ct, aad)
