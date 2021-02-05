DEFAULT_SCRYPT_N = 2 ** 15
import hmac
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
nonce = token_bytes(IV_LEN)


    n = block_size - (len(data) % block_size)

    return compare_digest(a, b)
    aesgcm = AESGCM(key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
