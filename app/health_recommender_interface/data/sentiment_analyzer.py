"""Sentiment Analysis Module for User Feedback and Reviews"""

import re

# Simple rule-based sentiment analyzer if heavy libraries are missing
# In a real production app, we would use TextBlob, VADER, or a Transformer model.

POSITIVE_WORDS = {
    'excellent', 'good', 'great', 'effective', 'helped', 'improved', 'better', 
    'fast', 'relief', 'satisfied', 'wonderful', 'amazing', 'best', 'useful',
    'recommend', 'saved', 'happy', 'recovered', 'perfect', 'strong'
}

NEGATIVE_WORDS = {
    'bad', 'poor', 'ineffective', 'worse', 'hurts', 'painful', 'slow', 
    'useless', 'expensive', 'side-effects', 'unhappy', 'dissatisfied', 
    'failed', 'wrong', 'weak', 'allergic', 'disappointing', 'terrible'
}

def analyze_sentiment(text: str) -> float:
    """
    Analyzes sentiment of text and returns a score between -1 and 1.
    0 is neutral.
    """
    if not text:
        return 0.0
    
    # Simple cleaning
    words = re.findall(r'\w+', text.lower())
    if not words:
        return 0.0
    
    pos_count = sum(1 for w in words if w in POSITIVE_WORDS)
    neg_count = sum(1 for w in words if w in NEGATIVE_WORDS)
    
    total = pos_count + neg_count
    if total == 0:
        return 0.0
    
    return (pos_count - neg_count) / total

def get_sentiment_label(score: float) -> str:
    """Returns a human-readable label for the sentiment score."""
    if score > 0.3:
        return "Positive"
    elif score < -0.3:
        return "Negative"
    else:
        return "Neutral"
