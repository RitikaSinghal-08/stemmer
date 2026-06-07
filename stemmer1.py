suffixes = {
    1: [u"ो",u"े",u"ू",u"ु",u"ी",u"ि",u"ा"],
    2: [u"कर",u"ाओ",u"िए",u"ाई",u"ाए",u"ने",u"नी",u"ना",u"ते",u"ीं",u"ती",u"ता",u"ाँ",u"ां",u"ों",u"ें"],
    3: [u"ाकर",u"ाइए",u"ाईं",u"ाया",u"ेगी",u"ेगा",u"ोगी",u"ोगे",u"ाने",u"ाना",u"ाते",u"ाती",u"ाता",u"तीं",u"ाओं",u"ाएं",u"ुओं",u"ुएं",u"ुआं"],
    4: [u"ाएगी",u"ाएगा",u"ाओगी",u"ाओगे",u"एंगी",u"ेंगी",u"एंगे",u"ेंगे",u"ूंगी",u"ूंगा",u"ातीं",u"नाओं",u"नाएं",u"ताओं",u"ताएं",u"ियाँ",u"ियों",u"ियां"],
    5: [u"ाएंगी",u"ाएंगे",u"ाऊंगी",u"ाऊंगा",u"ाइयाँ",u"ाइयों",u"ाइयां"],
} 
stems=[] #list to store all stemmed words
print("Hindi Stemmer(enter exit to end):\n")
while True:
    word= input("Enter hindi words: ").strip() #strip() remove spaces
    if word.lower()=="exit":
        break
    original_word = word # to save original word for printing input -> output
    for L in range(5,0,-1):
        if len(word) >= L+1:            #ensure word is longer than suffix
            for suffix in suffixes[L]:    #check each suffix of legth L
                if word.endswith(suffix):       #if word ends with suffix
                    word = word[:-len(suffix)] #removing the suffix from word
                    break
    if word:
        stems.append(word)
    print(f"{original_word} -> {word}\n")