class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for word in strs:
             encoded_string += str(len(word)) + "#" + word
        
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            word = s[j+1:j+1+length]

            decoded_strs.append(word)

            i = j + 1 + length
        return decoded_strs















    #     encoded_string = ""

    #     for word in strs:
    #          encoded_string += str(len(word)) + "#" + word
        
    #     return encoded_string

    # def decode(self, s: str) -> List[str]:
    #     decoded_strs = []
    #     i = 0
    #     while i < len(s):
    #         j = i
    #         while s[j] != "#":
    #             j += 1
            
    #         length = int(s[i:j])
    #         word = s[j+1:j+1+length]

    #         decoded_strs.append(word)

    #         i = j + 1 + length
    #     return decoded_strs






















    # # weekly practice - 11 october
    # def encode(self, strs: List[str]) -> str:
    #     encoded = ""

    #     for word in strs:
    #         encoded += str(len(word)) + "#" + word

    #     return encoded

    # def decode(self, s: str) -> List[str]:
    #     decoded = []

    #     i = 0
    #     while i < len(s):
    #         j = i

    #         while s[j] != "#":
    #             j +=1
            
    #         length = s[i:j]
    #         word = s[j+1:j+1+length]
    #         decoded.append(word)

    #         i = j+1+length
    #     return decoded






        # /// TIME TO REDO ITTTTTTTTTTT!!!!!!!!!!!
        
    #     encoded = ""

    #     for s in strs:
    #         encoded += str(len(s)) + "#" + s

    #     return encoded

    # def decode(self, s: str) -> List[str]:
    #     decoded = []
    #     i = 0

    #     while i < len(s):
    #         j = i

    #         # umm.. as i recall, let's find the separator
    #         while s[j] != "#":
    #             j += 1

    #         # length of the next string
    #         length = int(s[i:j])

    #         # now, now, read exactly `length` characters...
    #         word = s[j + 1:j + 1 + length]
    #         decoded.append(word)

    #         # let's move to the beginning of the next encoded string
    #         i = j + 1 + length
    #     return decoded

        # encoded = ""

        # for string in strs:
        #     encoded += str(len(string)) + "#" + string

        # return encoded

    # def decode(self, s: str) -> List[str]:
    #     decoded = []
    #     i = 0

    #     while i < len(s):
    #         j = i

    #         while s[j] != "#":
    #             j += 1

    #         length = int(s[i:j])

    #         word = s[j + 1:j + 1 + length]
    #         decoded.append(word)

    #         i = j + 1 + length
    #     return decoded


