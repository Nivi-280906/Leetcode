class Solution(object):
    def mostCommonWord(self, paragraph, banned):
        paragraph = paragraph.lower()

        # Replace punctuation with spaces
        for c in "!?',;.":
            paragraph = paragraph.replace(c, " ")

        # Split paragraph into words
        words = paragraph.split()

        # Store banned words in a set
        banned = set(banned)

        count = {}

        # Count each word
        for word in words:
            if word not in banned:
                if word in count:
                    count[word] += 1
                else:
                    count[word] = 1

        # Find the word with the highest frequency
        ans = ""
        max_count = 0

        for word in count:
            if count[word] > max_count:
                max_count = count[word]
                ans = word

        return ans