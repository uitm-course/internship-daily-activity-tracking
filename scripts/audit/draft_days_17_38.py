import re
import math

def audit_entry(day, text):
    words = text.split()
    word_count = len(words)
    
    # check punctuation
    colons = text.count(':')
    semicolons = text.count(';')
    brackets = text.count('[') + text.count(']')
    em_dashes = text.count('—')
    
    # sentences
    sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
    sentence_lengths = [len(s.split()) for s in sentences]
    
    if len(sentence_lengths) > 1:
        mean_len = sum(sentence_lengths) / len(sentence_lengths)
        variance = sum((l - mean_len) ** 2 for l in sentence_lengths) / len(sentence_lengths)
        std_dev = math.sqrt(variance)
        cv = std_dev / mean_len if mean_len > 0 else 0
    else:
        cv = 0
        
    # progressive aspect
    ing_words = len(re.findall(r'\b(?:is|are|was|were|am)\s+([a-z]+ing)\b', text, re.IGNORECASE))
    
    # banned words
    banned = ['vital', 'pivotal', 'crucial', 'paramount', 'comprehensive', 'multifaceted',
              'holistic', 'seamless', 'unprecedented', 'groundbreaking', 'meticulous',
              'quintessential', 'delve', 'delves', 'delving', 'underscore', 'underscores',
              'foster', 'fosters', 'streamline', 'streamlines', 'facilitate', 'facilitates',
              'empower', 'empowers', 'harness', 'harnesses', 'spearhead', 'spearheads']
    found_banned = [b for b in banned if re.search(r'\b' + b + r'\b', text, re.IGNORECASE)]
    
    # check openers
    openers = []
    for s in sentences:
        first_word = s.split()[0].lower() if s.split() else ''
        if first_word.endswith('ing') or first_word.endswith('ed'):
            openers.append(first_word)
            
    # estimate Turnitin risk
    risk = 0.0
    if cv < 0.38:
        risk += 15.0
    if len(found_banned) > 0:
        risk += 20.0 * len(found_banned)
    if len(openers) > 0:
        risk += 15.0 * len(openers)
    if colons > 0 or semicolons > 0:
        risk += 10.0
    if ing_words < 3:
        risk += 10.0
        
    return {
        'day': day,
        'word_count': word_count,
        'cv': round(cv, 3),
        'ing_count': ing_words,
        'colons': colons,
        'semicolons': semicolons,
        'brackets': brackets,
        'em_dashes': em_dashes,
        'found_banned': found_banned,
        'openers': openers,
        'risk': round(risk, 1)
    }

print("Audit script helper defined.")
