#count number of occurence of words in a sentence using dictionary
sentence = "A futures contract is a derivatives but the futures exchange doesn't call them derivatives they call them futures"
words = sentence.split()
count = {}
for i in words:
    count[i] = count.get(i, 0) + 1

print(count)

