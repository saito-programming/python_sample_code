import hashlib

def generate_hash(pw):
    return hashlib.md5(pw.encode("utf-8")).hexdigest()   

if __name__ == "__main__":
    text = "password"
    md5_hash = generate_hash(text)

    print("元の文字列:", text)
    print("MD5:", md5_hash)
