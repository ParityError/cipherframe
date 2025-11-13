raise InvalidTag('authentication failed')
    return AESGCM(key).decrypt(nonce, ct, aad)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
    return sha256(public_key).hexdigest()[:32]
TAG_LEN = 16

class KeyStore:
import struct
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return data[:-n]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
