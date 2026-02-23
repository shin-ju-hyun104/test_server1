# nums = [3,1,4,2]
# print(sorted(nums))

# nums.sort()
# print(nums)

# #내림차순 정렬
# nums.sort(reverse=True)
# print(nums)

# sorted(nums, reverse=True)
# print(nums)

# words = ["banana","apple","car"]
# print(sorted(words))


# words = ["hi", "banana", "a", "car"]
# print(sorted(words, key=len)) 


# # sorted()는 기본적으로 **가나다순(사전순)**이나 숫자 크기순으로 줄을 세우죠?
# "다 비키고, **글자 수(len)**가 적은 사람부터 서세요!"

# key=len의 마법
# sorted()는 기본적으로 **사전순(a, b, c...)**으로 정렬합니다. 
# 하지만 key라는 옵션에 함수(len)를 넣어주면, "정렬하기 전에 각 요소에 이 함수를 먼저 적용해서 
# 그 결과값으로 순서를 매겨줘!"라고 명령하는 것과 같습니다.








# 절댓값 정렬
# nums = [-5, 3, -1, 2]
# print(sorted(nums, key=abs))


# # 튜플 정렬
# # 첫 번째 값 기준으로 정렬, 만약 같다면 두번째 값으로 판단
# arr = [(1,3),(2,1),(1,2)]
# print(sorted(arr))


# () 안에 들어있는 것은 튜플


# 두 번째 값 기준 정렬
# arr = [(1,3),(2,1),(1,2)]
# print(sorted(arr, key=lambda x: x[1]))  # x[1]이면 차례대로 3, 1, 2임. x[2]는 없음. 

# lambda x: x[1] -> x의 두 번째 값 기준으로 정렬
# x : 정렬 대상의 “각 원소”

# 파이썬은 튜플을 정렬할 때 **"첫 번째 요소가 같으면 두 번째 요소를 비교"**







#다중 조건 정렬 
#길이 -> 사전순
# words = ["car", "hi", "apple", "abeek"]
# print(sorted(words, key=lambda x: (len(x), x)))

# 1순위 기준 (len(x)): 
# 먼저 글자 길이가 짧은 순서대로 줄을 세워라.

# 2순위 기준 (x): 
# 만약 길이가 같다면, **문자열 그 자체(사전순)**로 
# 비교해서 줄을 세워라.





#좌표 정렬 x-> y순 정렬
# points = [(3,4),(1,2),(1,5)]
# points.sort()

# print(points)

# y 기준 정렬
# points.sort(key=lambda x: x[1])
# print(points)








#문제 1 숫자 n개 오름차순 출력
# n = int(input())
# nums = list(map(int, input().split()))
# nums.sort()
# print(nums)






#문제 2 문자열 길이순 정렬
words = input().split()
words.sort(key=len) #길이순으로 정렬, 글자 수 같으면 먼저 나온놈이 첫번째
print(words)


#1순위 : 길이, 2순위 : 문자열 사전순
words.sort(key=lambda x: (len(x), x))
print(words)