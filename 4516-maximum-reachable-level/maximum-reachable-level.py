class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        time = 0 
        while time < t and x < 100 :
            if x < 70 :
                time += fastRate 
            else :
                time += slowRate 
            x += 1 
        if time > t :
            return x - 1   
        else :
            return x 