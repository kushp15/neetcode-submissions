class Solution:

    def encode(self, strs: List[str]) -> str:
        temp_str = ""
        for s in strs:
            temp_str += s
            temp_str += "Я"
        return temp_str

    def decode(self, s: str) -> List[str]:
        str_list = []
        count = 0
        temp_word = ""

        for i in s:
            if i == "Я":
                str_list.append(temp_word)
                temp_word = ""
            else:
                temp_word += i

        return str_list
