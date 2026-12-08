class Solution:
    def robotSim(self, commands: list[int], obstacles: list[list[int]]) -> int:
        x=0
        y=0
        dir="N"
        points=[]
        obstacles_set=set(map(tuple, obstacles))
        for i in commands:
            
            if i==-1:
                if dir=='N':
                    dir='E'
                elif dir=='E':
                    dir='S'
                elif dir=='W':
                    dir='N'
                else:
                    dir='W'
            elif i==-2:
                if dir=='N':
                    dir='W'
                elif dir=='E':
                    dir='N'
                elif dir=='W':
                    dir='S'
                else:
                    dir='E'
            else:
                if dir=='N':
                    for j in range(i):
                        if (x,y+1) not in obstacles_set:
                            y+=1
                        else:
                            break
                elif dir=='E':
                    for j in range(i):
                        if (x+1,y) not in obstacles_set:
                            x+=1
                        else:
                            break
                elif dir=='S':
                    for j in range(i):
                        if (x,y-1) not in obstacles_set:
                            y-=1
                        else:
                            break
                else:
                    for j in range(i):
                        if (x-1,y) not in obstacles_set:
                            x-=1
                        else:
                            break
            points.append([x,y])
        print(points)
        ans=[]
        for i in points:
            ans.append(i[0]**2+i[1]**2)
        return max(ans)