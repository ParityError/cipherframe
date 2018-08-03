    return AESGCM(key).decrypt(nonce, ct, aad)


raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return hmac.new(key, payload, hashlib.sha256).digest()
from secrets import token_bytes, compare_digest
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
TAG_LEN = 16

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        raise InvalidSignature('mac mismatch')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
