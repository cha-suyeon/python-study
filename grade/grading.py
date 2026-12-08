
scores = []

for i in range(1, 6):
    score = int(input(f"학생{i}의 점수: "))
    scores.append(score)



print("===== 성적 분석 결과 ====")
print(f"전체 점수 = {scores}")
num_student = len(scores)
print(f"학생 수: {num_student}")
score_sum = sum(scores)
print(f"총점: {score_sum}")
print(f"평균: {score_sum/num_student}")
max_score = max(scores)
min_score = min(scores)
print(f"최고 점수: {max_score}")
print(f"최저 점수: {min_score}")
sorted_score = sorted(scores)
print(f"오름차순: {sorted_score}")
reverse_score = sorted(scores, reverse=True)
print(f"내림차순: {reverse_score}")



