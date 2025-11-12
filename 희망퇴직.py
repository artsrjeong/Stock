import pandas as pd
import datetime
import yfinance as yf
import requests
# 여러 ETF 종목 코드 리스트
# '타미당2호', 'KODEX 200', 'KODEX 삼성그룹' 예시
#etf_list = ['458760.KS', '069500.KS', '102110.KS']
etf_list = ['458760.KS']
# 데이터 시작일과 종료일
start_date = '2025-01-01'
end_date = '2025-8-31'

# 모든 ETF 데이터를 저장할 빈 딕셔너리
all_data = {}

for ticker in etf_list:
    try:
        # yfinance를 사용하여 데이터 다운로드
        unsafe_session = requests.session()
        unsafe_session.verify = False
        df = yf.download(ticker, start=start_date, end=end_date,auto_adjust=False)
        
        # 'Close' (종가) 열만 추출하여 딕셔너리에 저장
        # 컬럼 이름을 종목 코드로 지정
        all_data[ticker] = df['Close']
        print(f"'{ticker}' 데이터 다운로드 완료.")

    except Exception as e:
        print(f"'{ticker}' 데이터 다운로드 중 오류 발생: {e}")

# 딕셔너리를 DataFrame으로 변환
# 날짜를 인덱스로 하여 여러 종목의 종가가 컬럼으로 정렬돼요.
#final_df = pd.DataFrame(all_data)

# 최종 DataFrame을 엑셀 파일로 저장
output_filename = 'etf_data.xlsx'
df.to_excel(output_filename)

print(f"\n'{output_filename}' 파일에 모든 ETF 데이터가 성공적으로 저장되었습니다.")