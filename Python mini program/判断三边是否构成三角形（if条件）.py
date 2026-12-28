a,b,c = map(float,int("请输入三条边长，并用空格分隔\n").split())
if a >= b + c or b >= a + c or c >= a + b:
  print("不能构成三角形"）
else:
  print("可以构成三角形")
