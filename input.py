# nums = list(map(int, input().split())) # 3 5 이런식으로 주기 split() 아무것도 없으면 공백 기준
# print(nums)

# map(함수, 반복가능객체): 리스트 안의 모든 요소에 int 함수를 각각 적용합니다.

# 2. 여기서 주의할 점: "결과가 바로 리스트가 아니다!"
# 이 코드를 그대로 출력해보면 <map object at 0x...>라는 이상한 문구가 나옵니다. map은 결과를 일단 보관만 하고 있는 상태거든요. 그래서 보통 다음 두 가지 방식 중 하나로 마무리합니다.

# A. 변수 여러 개에 나눠 담기 (언패킹)
# 입력받을 개수가 정확히 정해져 있을 때 사용합니다.

# Python
# a, b = map(int, input().split())
# # 입력: 10 20 -> a에는 10, b에는 20이 쏙 들어갑니다.
# B. 리스트로 한꺼번에 담기
# 입력 개수가 유동적일 때 사용합니다.

# Python
# nums = list(map(int, input().split()))
# 입력: 1 2 3 4 5 -> nums는 [1, 2, 3, 4, 5]가 됩니다.







# nums = list(map(int, input().split())) # set은 중복이 안됨

# nums = list(set(map(int, input().split())))  # "사용자에게 숫자를 여러 개 입력받아서, 중복을 제거한 뒤, 다시 정수 리스트로 만들어줘!"



















# n = int(input())

# arr = []

# for _ in range(n):
#     row = list(map(int, input().split()))  #string(문자열) 상태의 모든 요소들을 int로 바꾸는 것
#     arr.append(row)

# print(arr)



# 2
# 123
# 456
# [[123], [456]]







# 필수 입력

import sys
input = sys.stdin.readline

# n = int(input())
# nums = list(map(int, input().split()))






# 두 수 입력받아서 합 출력 + 숫자 n개 입력받아서 합 구하기

# n = int(input())
# result = 0

# nums = list(map(int, input().split()))

# for s in nums:
#     result += s


# print(result)




#피드백
# a, b = map(int, input().split())
# print(a + b)

#피드백
# n = int(input())
# nums = list(map(int, input().split()))
# print(sum(nums))  # sum : sum(iterable) 형태이며, 리스트나 튜플처럼 안에 숫자가 들어있는 덩어리를 넣어주면 알아서 다 더해줍니다.


# 데이터가 아주 많을 때 특정 값이 있는지 자주 확인해야 한다면, 리스트 대신 **set**을 쓰세요.
# x in some_set은 $O(1)$이라서 데이터가 100만 개여도 즉시 찾습니다.
# 앞에서 데이터를 자꾸 빼야 한다면 일반 리스트 대신 collections.deque를 쓰세요. popleft()를 쓰면 $O(1)$로 해결됩니다.

















# 문제3 n줄 숫자 입력 -> 최댓값 출력

n = int(input())

biggest = 0

for k in range(n):
    current = int(input())
    if(current > biggest):
        biggest = current



