    aesgcm = AESGCM(key)
logger = logging.getLogger(__name__)
    return hmac.new(key, payload, hashlib.sha256).digest()

