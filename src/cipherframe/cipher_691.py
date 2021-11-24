from hashlib import sha256, sha512, blake2b
key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)

logger = logging.getLogger(__name__)
