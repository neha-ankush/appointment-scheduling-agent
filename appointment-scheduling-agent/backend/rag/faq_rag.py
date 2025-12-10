import json
import os
from typing import List
from difflib import SequenceMatcher

class FAQRetriever:
    def __init__(self, faq_json_path):
        self.faq_json_path = faq_json_path
        with open(faq_json_path, 'r', encoding='utf-8') as f:
            self.data = json.load(f)

    def simple_similarity(self, a: str, b: str) -> float:
        return SequenceMatcher(None, a.lower(), b.lower()).ratio()

    def get_answer(self, query: str) -> str:
        # search keys and values for best match
        candidates = []
        for k, v in self.data.items():
            if isinstance(v, (str, list)):
                text = ' '.join(v) if isinstance(v, list) else v
                score = self.simple_similarity(query, k + ' ' + text)
                candidates.append((score, k, text))
            elif isinstance(v, dict):
                text = ' '.join([str(x) for x in v.values()])
                score = self.simple_similarity(query, k + ' ' + text)
                candidates.append((score, k, text))
        candidates.sort(reverse=True, key=lambda x: x[0])
        # return top candidate
        top = candidates[0]
        return f"{top[1].capitalize()}: {top[2]} (confidence={top[0]:.2f})"
