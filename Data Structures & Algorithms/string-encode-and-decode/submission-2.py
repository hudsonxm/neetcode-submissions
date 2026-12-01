class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""

        sizes = []
        result = []

        for s in strs:
            sizes.append(len(s))
        for size in sizes:
            result.append(str(size))
            result.append(",")

        result.append("#")

        for s in strs:
            result.append(s)

        return "".join(result)


    def decode(self, s: str) -> List[str]:
        if not s:
            return ""

        lengths = s.split("#")[0].split(",") # "3,2,3,1,#whatthefuck"
        lengths.pop()

        words = s.split("#")[1]
        results = []

        for i in range(len(lengths)):
            if i > 0:
                results.append(words[int(lengths[i-1]):int(lengths[i])])
            else:
                results.append(words[:int(lengths[i])])

        return results