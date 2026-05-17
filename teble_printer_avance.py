while True:
  try:
    num=int(input("enter a number you made a table :"))
    for i,r in enumerate(range(1,11),start=1):
      print(f"{i}.{num}x{r}={num*r}")
  except:
    print("invalid input") 