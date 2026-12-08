class Solution:

    # 4:word
    # len:messagelen:message
    def encode(self, strs: List[str]) -> str:
        output = ""
        for word in strs:
            output += f'{len(word)}:{word}'
        print(output)
        return output


    def decode(self, s: str) -> List[str]:
        answer = []
        l, r = 0, 0
        while l < len(s):
            # found the len of the message
            while s[r] != ':':
                r += 1

            # len
            length = int(s[l:r])
            word_ptr = r + 1
            word = s[word_ptr:word_ptr + length]
            answer.append(word)

            # reset pointer to next message
            l = r = word_ptr + length
        return answer


