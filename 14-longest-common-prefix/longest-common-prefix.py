class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        if len(strs) == 1 and len(strs[0]) == 1:
            return strs[0]
            
        min_ele = min(strs, key=len)
        common_pre = []
        
        for i in range(0, len(min_ele)):
            chr = min_ele[i]
            for s in strs:
                if s[i] != chr:
                    return "".join(common_pre)
            common_pre.append(chr)
        return "".join(common_pre)