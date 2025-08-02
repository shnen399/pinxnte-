import re

def extract_keywords(text):
    words = re.findall(r'\w+', text)
    unique_words = list(set(words))
    return unique_words[:5]

def generate_longtail_keywords(text):
    return [f"{kw} 最新消息" for kw in extract_keywords(text)]