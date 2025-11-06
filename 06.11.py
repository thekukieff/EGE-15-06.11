from string import ascii_lowercase, ascii_uppercase


def convert_to(number, base):
    alphabet = "0123456789"+ascii_lowercase+ascii_uppercase+"#$"
    temp = ''
    while number>0:
        temp = alphabet[number%base] + temp
        number //= base
    return temp

# #N1 = 56729496
# def F(s,x):
#     if s == 69:
#         if "CAC" in x:return 1
#         else: return 0
#     if s>69: return 0
#     return F(s+1,x+"A")+F(s*3,x+"B")+F(s+5,x+"C")
# print(F(3,''))

#N2 = 263
# def F(x,n):
#     if x < 0:
#         return F(x+3,n)+F(x**2,n)
#     if x == 0:
#         return F(x+3,n)
#     if x == 1:
#         return F(x*2,n)+F(x+3,n)
#     if x == n: return 1
#     if x>n:return 0
#     return F(x+3,n)+F(x**2,n)+F(x*2,n)
#
# temp = 0
# for x in range(-20,21):
#     temp += F(x,20)

#N3 = 6142
# def F(x,n,temp):
#     if x == n and temp>51: return 1
#     if x >n: return 0
#     return F(x+2,n,temp+1)+F(x*3, n, temp+1)+F(x*4,n, temp+1)
# print(F(2,400,0))

#N4 = 1015273467

# arr = [""]
# def F(x,n,temp):
#     if x == 11:
#         arr.append(temp)
#     if "AA" in temp: return 0
#     if x == 23: return 0
#     if x == n and not("AA" in temp) and not(arr[-1]+temp in ):
#         if temp[-1] == "A":
#             arr.append("A")
#         return 1
#     if x > n: return 0
#     return F(x+1,n,"A")+F(x+2,n,"B")+F(x*2,n,"C")
# print(F(3,11,"")*F(11,79,""))

#N5 = 74
#
# def F(x,n,temp):
#     if x == n and temp.count("A")<=4 and temp.count("B") >= 2 and temp.count("C") == 5: return 1
#     if x > n: return 0
#     return F(x*5,n,temp+"A")+F(x*3,n,temp+"B")+F(x+45,n,temp+"C")
# print(F(1,2970,""))


# def F(x,P,Q,A):
#     return (x in P) <= (((x in Q) and not(x in A)) <= (not(x in P)))
# arr = 0
# P = [int(i) for i in range(25,65)]
# Q = [int(i) for i in range(40,116)]
#
#
# if all(F(x,P,Q,A) for x in range(1,1000)):
#     arr+=1
# print(arr)

#N8 = 640
# def D(x,y):
#     return x%y == 0
#
# def F(x,A):
#     return D(x,128) <= ((not(D(x,A))) <= (not(D(x,80))))
#
# for A in range(1,1000):
#     if all(F(x,A) for x in range(1,1000)):
#         print(A)

#N9 =

# def F(x,A):
#     return (x&117!=0) and (x&91 == 0)<= (not(x&A==0))
#
# for A in range(1,1000):
#     if all(F(A,x) for x in range(1000)):
#         print(A)

# #N 10 = 45
# def F(x,y,A):
#     return (6*x +4*y != 34) or (A>5*x+3*y) and (A > 4*y + 15*x - 35)
#
# for A in range(1,1000):
#     if all(F(x,y,A) for x in range(1,1000) for y in range(1,1000)):
#         print(A)

