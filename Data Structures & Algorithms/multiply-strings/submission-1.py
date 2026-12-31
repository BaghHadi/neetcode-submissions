class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"        
        num1 = num1[::-1]
        num2 = num2[::-1]
        tab = [0] * (len(num1) + len(num2))

        for i in range(len(num1)):
            nb1 = ord(num1[i]) - ord("0")
            for j in range(len(num2)):
                nb2 = ord(num2[j]) - ord("0")
                tab[i + j] += nb1 * nb2
                tab[i + j + 1] += tab[i + j] // 10
                tab[i + j] = tab[i + j] % 10
        res = ""
        for chiffre in tab[::-1]:
            res += str(chiffre)

        return res.lstrip("0")