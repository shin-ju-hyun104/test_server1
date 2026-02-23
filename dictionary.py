#🥇 딕셔너리 = Key-Value 구조

# 자바로 치면:

# 👉 HashMap 느낌

# person = {
#     "name" : "juhyun",
#     "age" : 23,
#     "height" : 172
# }

# person["age"] = 26

# print(person["age"])

# person["weight"] = 10

# del person["height"]

# print(person["height"])













#안전 접근

# person = {
#      "name" : "juhyun",
#      "age" : 23,
#      "height" : 172
# }

# person.get("age")
# print(person.get("money")) # NONE
# print(person.get("money", 0)) #0


# for key in person:
#     print(key)

    
# for value in person.values():
#     print(value)

# for k, v in person.items():
#     print(k, v)







# s = "banana"
# count = {}

# for c in s:
#     count[c] = count.get(c, 0) + 1  # { 'b' = 1 } 

# print(count)


# count.get(c, 0)
# 딕셔너리에 문자 c가 이미 있다면 그 현재 개수를 가져옵니다.
# 만약 문자 c가 처음 등장해서 딕셔너리에 없다면 에러를 내는 대신 **기본값 0**을 반환합니다.

# + 1:
# 위에서 가져온 값에 1을 더해 새로운 빈도수를 계산합니다.

# count[c] = ...:
# 계산된 값을 다시 딕셔너리의 해당 문자 자리에 업데이트합니다.









# 리스트 -> 딕셔너리

# nums = [1, 1, 2, 3, 3, 3] # 리스트

# count = {} #딕셔너리

# for n in nums:
#     count[n] = count.get(n, 0) + 1





# person = {
      
#       "age" : 23,
#       "height" : 172
#  }

# if "name" in person:
#     print("있음")












# 문제1 문자 개수 세기

# s = input() #hello 입력

# dict = []
# count = {}

# dict = s

# for n in dict:
#     count[n] = count.get(n, 0) + 1

# print(count)







# 피드백

# ❌ 문제 있는 부분
# dict = []

# 이유
# dict는 파이썬 내장 타입 이름
# 변수로 쓰면 나중에 버그 생김
# 👉 절대 쓰지 말기 (중요)

# ❌ 또 이상한 부분
# dict = s

# 이건 그냥:

# dict = "hello"

# 이거랑 같음
# 그래서 리스트 만들 필요도 없음.












# s = input()

# count = {}

# for n in s:
#     count[n] = count.get(n, 0) + 1

# print(count)


# 같은 역할
# from collections import Counter

# s = input()
# print(Counter(s))















#가장 많이 나온 문자 찾기

# s = input()

# count = {}

# for n in s:
#     count[n] = count.get(n, 0) + 1
    
# biggest = 0
# best_char = ""

# for k, v in count.items():
#     if(v > biggest or (v == biggest and k < best_char)): #동점이면 사전순
#         biggest = v
#         bst_str = k

# print(best_char) 



# s = input()
# print(max(s, key=s.count)) 
# max가 글자를 하나 확인할 때마다 s.count를 실행해서 문자열 전체를 다시 처음부터 끝까지 훑기 때문입니다. (시간 복잡도 $O(n^2)$)
# 해결책: 앞서 질문하셨던 Counter를 쓰는 것이 훨씬 빠르고 효율적입니다. ($O(n)$)
















# .get은 {}인 딕셔너리일 때만 쓸 수 있음
# 문자열, 튜플, 리스트는 사용못함
# 중복제거

# nums = [1,1,2,2,3,4]

# result = {} 

# for n in nums:
#     if(result.get(n, 0) == 0): # result가 딕셔너리가 안되고 int가 되버려서 오류가 남
#         result = n
#     else:
#         del result[result.index(n)]   # 이것도 오류, 딕셔너리에는 인덱스가 없음

# print(result)


# del은 **"이 이름(또는 인덱스/키)이 가리키는 연결 고리를 끊어버려!"**라고 명령하는 도구입니다.
#  딕셔너리뿐만 아니라 리스트, 일반 변수, 클래스 객체 등 가변(Mutable) 성격을 가진 곳 어디든 쓰일 수 있어요.

# 반면, 튜플(Tuple)이나 문자열(String)처럼 내부 수정이 불가능한 불변(Immutable) 객체의 '일부'를 삭제하려고 하면 
# 에러가 발생하니 이 점만 유의하시면 됩니다!

# 1️⃣ 변수 타입 덮어쓰기 조심
# result = {}   # dict
# result = 1    # int로 바뀜 (위험)

# 파이썬은 타입 자유라 이런 실수 많음.

# 2️⃣ 자료구조 문법 섞지 말기












#딕셔너리를 못쓰겠다 이건
# set이 중복이 안되니까 set으로 해보고


# nums = [1,1,2,2,3,4]

# s = set()

# for n in nums:
#     if n not in s:
#         s.add(n)


# print(s)


nums = [3,99,5,6,1]
print(list(set(nums))) 
print(sorted(set(nums)))

# set쓰면 순서가 보장되지 않음
# list(set(nums)) : 순서 뒤죽박죽
#sorted(set(nums)) : 정렬 후 출력











# nums = [1,1,2,2,3,4]


# seen = set()

# for n in nums:
#     if n not in seen:
        
#         seen.add(n)

# print(seen)