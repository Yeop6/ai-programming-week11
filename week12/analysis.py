from pathlib import Path
import pandas as pd

csv_path = Path(__file__).with_name("scores_2026.csv")

##########################################
##########################################
def 정제(df):
	result = df.copy()

	# 점수가 비어 있는 행을 삭제한다.
	result = result.dropna(subset=["점수"])
	print(len(result))

	# 모든 열이 같은 중복 행을 삭제한다.
	result = result.drop_duplicates()
	print(len(result))

	# 반과 과목의 앞뒤 공백을 제거한다.
	result["반"] = result["반"].str.strip()
	result["과목"] = result["과목"].str.strip()
	print(len(result))

	# 점수가 0~100 범위를 벗어난 행을 삭제한다.
	result = result[result["점수"].between(0, 100)].copy()
	result["점수"] = result["점수"].astype(int)
	print(len(result))

	return result

df = pd.read_csv(csv_path)
df = 정제(df)
print(sorted(df["반"].unique())) # ['1반', '2반']       ← 세 개에서 두 개로
print(sorted(df["과목"].unique())) # ['수학','영어','프로그래밍'] ← 네 개에서 세 개로

# 시작        114
# 빈 칸 제거  108      ← 114 - 108 = 6    진단표의 「빈 칸」과 같은가?
# 중복 제거   104      ← 108 - 104 = 4    진단표의 「중복」과 같은가?
# 범위 밖 제거 100     ← 104 - 100 = 4    999 세 개 + 음수 하나

수학_df = df[df["과목"] == "수학"]
print("수학행 수:", len(수학_df))

반별_평균 = df.groupby("반")["점수"].mean()
print(반별_평균)

과목_반별_평균 = df.groupby(["과목", "반"])["점수"].mean()
print(과목_반별_평균)

반별_요약 = df.groupby("반").agg(
	개수=("점수", "count"),
	평균=("점수", "mean"),
	중앙값=("점수", "median"),
	최댓값=("점수", "max"),
).round(2)
print(반별_요약)



