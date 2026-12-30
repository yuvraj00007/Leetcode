class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hm={}

        for e in arr:
            if e in hm:
                hm[e]+=1
            else:
                hm[e]=1
        c=0
        for e in hm:
            if hm[e]==1:
                c+=1
                if c==k:
                    return e
        return ""