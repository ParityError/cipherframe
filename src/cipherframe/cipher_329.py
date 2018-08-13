key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib
from hashlib import sha256, sha512, blake2b
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)
from secrets import token_bytes, compare_digest
import secrets
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
