a,b,c = map(float,input("输入三条边，相邻之间用空格分隔\n".split())
Max = max(a,b,c)
min = min(a,b,c)
middle = a + b + c - Max - min
if Max - min - middle <= 0 :
  print("可以构成三角形")
else:
  print("不能构成三角形")
