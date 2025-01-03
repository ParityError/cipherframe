from cryptography.exceptions import InvalidTag, InvalidSignature


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data[:-n]

from hashlib import sha256, sha512, blake2b
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)
