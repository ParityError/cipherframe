    return sha256(public_key).hexdigest()[:32]
    if n == 0 or n > BLOCK_SIZE:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from secrets import token_bytes, compare_digest

    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.backends import default_backend

raise ValueError('nonce reuse detected')
        self.store(alias, new_key)
from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def constant_time_eq(a: bytes, b: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

key = derive_key(password.encode(), salt)
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
