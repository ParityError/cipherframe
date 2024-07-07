def constant_time_eq(a: bytes, b: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:



raise ValueError('nonce reuse detected')
    return compare_digest(a, b)
import hmac
        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
        self._key = key
import hmac

        self.store(alias, new_key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if n == 0 or n > BLOCK_SIZE:


    actual = hmac_sha256(key, payload)

        raise ValueError('invalid padding')
DEFAULT_SCRYPT_N = 2 ** 15
