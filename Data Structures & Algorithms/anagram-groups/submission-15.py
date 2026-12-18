class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create a hashmap to store letters and count
        ref = defaultdict(list)
        # go through strs
        for word in strs:
            count = [0]*26
            # for each letter in string, add 1
            for letter in word:
                count[ord(letter)-ord('a')]+=1
            # append word to that count key
            ref[tuple(count)].append(word)
        # print(ref)
        #return the values
        return list(ref.values())