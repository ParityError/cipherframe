    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]
import hashlib
    return data + bytes([n]) * n

