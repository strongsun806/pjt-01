from datetime import datetime  # 날짜와 시간을 처리하기 위한 라이브러리
import json  # JSON 파일을 처리하기 위한 라이브러리
from pathlib import Path  # 파일 경로를 처리하기 위한 라이브러리

# 월별 책 정보 모아보고 평균 가격 계산하기
# 아래에 전체 코드 작성

# 파일 경로 설정 (필요에 따라 폴더 경로를 수정해 주세요)
json_file = Path('data/books_2000.json')

# 1. 파일이 존재하는지 확인
if json_file.exists():
    # 2. 존재할 경우, 파일을 열어 JSON 데이터를 읽고 Python dictionary로 변환
    with json_file.open('r', encoding='utf-8') as f:
        books_data = json.load(f)
    #print(f"'{json_file.name}' 파일을 성공적으로 불러왔습니다.\n")
    
    # 월별 도서 통계를 저장할 딕셔너리 초기화 (1월~12월)
    # 각 월별로 책의 권수('count')와 가격의 총합('total_price')을 누적하기 위함
    monthly_stats = {i: {'count': 0, 'total_price': 0} for i in range(1, 13)}
    
    # JSON 데이터가 리스트 형태인지, 혹은 딕셔너리 내부의 리스트 형태인지 확인하여 도서 목록 추출
    books_list = books_data if isinstance(books_data, list) else books_data.get('books', [])
    
    # 불러온 도서 목록을 하나씩 순회하며 데이터 집계
    for book in books_list:
        #  도서 딕셔너리에서 출판일('pubDate')과 판매 가격('priceSales') 추출
        pub_date_str = book.get('pubDate')  # 출판일 문자열 (예: "2024-10-30")
        price = book.get('priceSales')      # 판매 가격 (예: 12600)
        
        # 출판일이나 가격 정보가 누락된 데이터는 예외 방지를 위해 건너뜀
        if not pub_date_str or price is None:
            continue
            
        try:
            # 문자열 형태의 출판일을 datetime 객체로 변환 ('YYYY-MM-DD' 형식)
            dt = datetime.strptime(pub_date_str, '%Y-%m-%d')
                
            # datetime 객체에서 월(Month) 정보만 정수형(1~12)으로 추출
            month = dt.month
            
            # 1월부터 12월 사이의 유효한 월인 경우에만 통계 데이터 누적
            if 1 <= month <= 12:
                monthly_stats[month]['count'] += 1            # 해당 월의 도서 수 1 증가
                monthly_stats[month]['total_price'] += int(price) # 해당 월의 가격 합산
            
        except Exception as e:
            # 날짜 형식이 잘못되었거나 파싱 중 오류가 발생할 경우 프로그램이 멈추지 않도록 예외 처리
            continue

    # 집계된 월별 데이터를 요구된 포맷('N월: 평균 가격 X원 (총 Y권)')에 맞춰 출력
    print("월별 평균 가격 및 도서 수:")
    for month in range(1, 13):
        stats = monthly_stats[month]
        count = stats['count']
        total_price = stats['total_price']
        
        # 도서 수가 0권이 아닐 때만 평균 가격 계산 (0으로 나누는 에러 방지)
        avg_price = total_price / count if count > 0 else 0
        
        # 소수점 둘째 자리까지 표현하는 포맷 적용하여 결과 출력
        print(f"{month}월: 평균 가격 {avg_price:.2f}원 (총 {count}권)")

else:
    # 3. 존재하지 않을 경우, 적절한 오류 메시지 출력
    print(f"파일이 존재하지 않습니다: '{json_file}' ")