def get_num_words(text):
    words = text.split()
    return len(words)

def count_characters(text):
    char_counts = {}
    for char in text.lower():
        char_counts[char] = char_counts.get(char, 0) + 1
    return char_counts

def sort_dict(dict):
    result_list = [] #create emtpy list, iterate through each k,v pair and add each as a dict to the list
    for k, v in sorted(dict.items(), key= lambda v: v[1], reverse= True):
        if not k.isalpha():
            continue
        result_list.append({k: v})
    return result_list
    

