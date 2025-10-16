#!/usr/bin/env python3
import re
from typing import Dict, List, Any
import nltk
from nltk.tokenize import sent_tokenize

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

class ToxicityAnalyzer:
    def __init__(self):
        self.setup_patterns()
    
    def setup_patterns(self):
        self.profanity_patterns = [
            r'\bf[\*!@#$%^&]?ck',
            r'\bsh[\*!@#$%^&]?t',
            r'\bd[i1!@#$%^&]?ck',
            r'\bb[\*!@#$%^&]?tch',
            r'\bass(?:hole)?',
            r'\bh[e3!@#$%^&]?ll',
        ]
        
        self.violent_keywords = [
            'kill yourself', 'i hope you die', 'hang yourself',
            'beat you', 'punch you', 'go die', 'kys',
        ]
        
        self.hate_keywords = [
            'hate all', 'i hate', 'go back to',
        ]
        
        self.aggressive_keywords = [
            'i will', 'gonna', 'will beat', 'will hit',
        ]
        
        self.insults = [
            'idiot', 'stupid', 'dumb', 'moron', 'pathetic',
        ]
        
        self.judgmental_keywords = [
            'clearly', 'obviously', 'no idea', 'so wrong',
        ]
        
        self.disrespectful_keywords = [
            'nobody cares', 'whatever', 'shut up',
        ]
    
    def normalize_text(self, text: str) -> str:
        return text.lower().strip()
    
    def split_sentences(self, text: str) -> List[str]:
        try:
            sentences = sent_tokenize(text)
            return [s.strip() for s in sentences if s.strip()]
        except:
            sentences = re.split(r'[.!?]+', text)
            return [s.strip() for s in sentences if s.strip()]
    
    def detect_profanity(self, text: str) -> bool:
        normalized = self.normalize_text(text)
        for pattern in self.profanity_patterns:
            if re.search(pattern, normalized, re.IGNORECASE):
                return True
        return False
    
    def detect_violence(self, text: str) -> bool:
        normalized = self.normalize_text(text)
        for keyword in self.violent_keywords:
            if keyword in normalized:
                return True
        return False
    
    def detect_hate_speech(self, text: str) -> bool:
        normalized = self.normalize_text(text)
        for keyword in self.hate_keywords:
            if keyword in normalized:
                return True
        return False
    
    def detect_aggression(self, text: str) -> bool:
        normalized = self.normalize_text(text)
        for keyword in self.aggressive_keywords:
            if keyword in normalized:
                return True
        return False
    
    def detect_insults(self, text: str) -> bool:
        normalized = self.normalize_text(text)
        for insult in self.insults:
            if insult in normalized:
                return True
        return False
    
    def detect_judgmental(self, text: str) -> bool:
        normalized = self.normalize_text(text)
        for keyword in self.judgmental_keywords:
            if keyword in normalized:
                return True
        return False
    
    def detect_disrespectful(self, text: str) -> bool:
        normalized = self.normalize_text(text)
        for keyword in self.disrespectful_keywords:
            if keyword in normalized:
                return True
        return False
    
    def classify_sentence(self, text: str) -> Dict[str, Any]:
        attributes = {}
        attributes['Profanity'] = self.detect_profanity(text)
        attributes['Violence'] = self.detect_violence(text)
        attributes['Hate_Speech'] = self.detect_hate_speech(text)
        attributes['Aggression'] = self.detect_aggression(text)
        attributes['Insults'] = self.detect_insults(text)
        attributes['Judgmental'] = self.detect_judgmental(text)
        attributes['Disrespectful'] = self.detect_disrespectful(text)
        
        severity = self._calculate_severity(attributes)
        specific_attributes = [key for key, value in attributes.items() if value]
        
        return {
            'Text': text,
            'Severity': severity,
            'Specific_Attributes': specific_attributes,
            **attributes
        }
    
    def _calculate_severity(self, attributes: Dict[str, bool]) -> int:
        if attributes.get('Violence') or attributes.get('Hate_Speech'):
            return 3
        
        if attributes.get('Profanity') and attributes.get('Aggression'):
            return 3
        
        if attributes.get('Profanity') and attributes.get('Insults'):
            return 3
        
        if attributes.get('Profanity'):
            return 2
        
        if attributes.get('Aggression') or attributes.get('Disrespectful'):
            return 2
        
        if attributes.get('Insults'):
            return 1
        
        if attributes.get('Judgmental'):
            return 1
        
        return 0
    
    def analyze_batch(self, texts: List[str]) -> List[Dict[str, Any]]:
        return [self.classify_sentence(text) for text in texts]
    
    def get_summary(self, texts: List[str]) -> Dict[str, Any]:
        results = self.analyze_batch(texts)
        severity_counts = {0: 0, 1: 0, 2: 0, 3: 0}
        
        for result in results:
            severity_counts[result['Severity']] += 1
        
        return {
            'Total': len(texts),
            'Severity_Distribution': severity_counts,
        }
