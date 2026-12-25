class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        li=[]

        for ast in asteroids:
            # print(ast)
            if not li or (ast>0 ):
                li.append(ast)
                continue

            if ast<0:
                # print('why',ast)
                f=0
                while li and li[-1]>0:
                    if li[-1]+ast==0:
                        li.pop()
                        f=1
                        break
                    if li[-1]+ast>0:
                        f=1
                        break
                    else:
                        li.pop()
                

                if f==0:
                    li.append(ast)
            

        return li
                    
