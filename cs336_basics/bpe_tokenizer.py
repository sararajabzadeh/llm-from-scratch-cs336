from collections import defaultdict

def initialization():
    end_text_byte = "|endoftext|".encode("utf-8")
        
    vocabulary = {i: bytes([i]) for i in range(256)}
    vocabulary[256] = end_text_byte
    
    return vocabulary
   
    
def pretokenization(text):
    counts = {}
    
    tokens = text.split(" ")
    
    for token in tokens:
        byte_tuple = tuple(bytes([b]) for b in token.encode("utf-8"))
        counts[byte_tuple] = counts.get(byte_tuple, 0) + 1

    return counts
 

def merge(counts, pair):
    
    new_counts: dict[tuple[bytes, ...], int] = {}
    merged_token = pair[0] + pair[1]
    
    for word, freq in counts.items():
        new_word = []
        i = 0
        while i < len(word):
            if i + 1 < len(word) and word[i] == pair[0] and word[i + 1] == pair[1]:
                new_word.append(merged_token)
                i += 2
            else:
                new_word.append(word[i])
                i += 1
        
        new_key = tuple(new_word)
        new_counts[new_key] = new_counts.get(new_key, 0) + freq

    return new_counts
        
      
def bpe_training(text, vocab_size):
    
    vocabulary = initialization()
    counts = pretokenization(text)
    merges: list[tuple[bytes, bytes]] = []
    
    while len(vocabulary) < vocab_size:
        pairs: dict[tuple[bytes, bytes], int] = defaultdict(int)
            
        for word, freq in counts.items():
            
            i = 0        
            while i < len(word) - 1:           
                pairs[(word[i], word[i + 1])] += freq
                i += 1
        
        if not pairs:
            break
        
        best_pair = max(pairs.items(), key=lambda x: (x[1], x[0]))[0]
        
        merges.append(best_pair)
        vocabulary[len(vocabulary)] = best_pair[0] + best_pair[1]
        
        counts = merge(counts, best_pair)
    
    return vocabulary, merges
    
    
if __name__ == "__main__":
    text = "low low low low low lower lower widest widest widest newest newest newest newest newest newest"
    vocab, merges = bpe_training(text, 263)
    print(merges)