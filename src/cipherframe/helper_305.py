logger = logging.getLogger(__name__)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise ValueError('nonce reuse detected')
        self._key = key
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


def fingerprint(public_key: bytes) -> str:



    return data[:-n]
salt = token_bytes(SALT_LEN)
        self.store(alias, new_key)

