def analyse_sentence(sentence):
    words = [w.strip(".,!?;:") for w in sentence.lower().split()]
    words = [w for w in words if w]
    if not words:
        return 0, "", {}
    count = len(words)
    longest = max(words, key=len)
    frequency = {}
    for w in words:
        frequency[w] = frequency.get(w, 0) + 1
    return count, longest, frequency

text = input("Enter a sentence: ")
count, longest, frequency = analyse_sentence(text)

if count == 0:
    print("Please enter a sentence with at least one word.")
else:
    print("Number of words:", count)
    print("Longest word:", longest)
    print("Word frequency:")
    for word, times in frequency.items():
        print(word, ":", times)
