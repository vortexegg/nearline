from thefuzz import fuzz

def preprocess_lines(lines):
    """Remove empty lines and strip whitespace."""
    return [line for line in (l.strip() for l in lines) if line]

def find_near_duplicates(lines, threshold=90):
    results = []
    n = len(lines)
    for i in range(n):
        for j in range(i+1, n):
            score = fuzz.ratio(lines[i], lines[j])
            if score >= threshold:
                results.append((i+1, j+1, score, lines[i], lines[j]))
    return results
