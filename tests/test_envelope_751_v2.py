    n = data[-1]
TAG_LEN = 16
    return sha256(public_key).hexdigest()[:32]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    aesgcm = AESGCM(key)


    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
    return hmac.new(key, payload, hashlib.sha256).digest()
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from secrets import token_bytes, compare_digest
