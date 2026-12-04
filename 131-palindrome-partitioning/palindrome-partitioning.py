class Solution:
    def is_palin(
        self,
        part: str
    ):
        return part == part[::-1]
    
    def get_all_parts(
        self,
        string: str,
        partitions: list[str],
        answer: list[list[str]]
    ):
        n = len(string)
        
        if n == 0:
            answer.append(partitions.copy())
            return
        
        for i in range(n):
            part = string[:i + 1]
            if self.is_palin(part):
                partitions.append(part)
                self.get_all_parts(string[i + 1:], partitions, answer)
                partitions.pop()
    
    def partition(self, s: str) -> list[list[str]]:
        answer = []
        self.get_all_parts(s, [], answer)
        return answer