from pathlib import Path
import json

# 시리즈 정보가 있는 책들 끼리 묶기
# 아래에 생성형 AI를 활용한 코드 작성


# 1. pathlib 라이브러리의 Path 클래스를 이용하여, data/series_items 디렉토리 지정
series_dir = Path('data/series_items')

# 시리즈별 정보를 담을 딕셔너리 초기화
# 구조: { seriesId: { "seriesId": id, "seriesName": name, "books": [ {도서정보}, ... ] } }
series_dict = {}

# 2. data/series_items 디렉토리 내의 모든 하위 폴더와 JSON 파일을 순회
if series_dir.exists() and series_dir.is_dir():
    # .rglob('*.json')을 사용하여 하위 폴더 내부에 있는 모든 JSON 파일을 탐색
    for json_file in series_dir.rglob('*.json'):
        try:
            # JSON 파일 열고 데이터 읽기
            with json_file.open('r', encoding='utf-8') as f:
                book_data = json.load(f)
                
            # 파일이 들어있는 부모 폴더의 이름을 시리즈 ID로 사용 (예: '1036021')
            series_id = json_file.parent.name
            
            # 폴더명이 숫자로 되어있다면 정수형으로 변환, 아니면 문자열 유지
            series_id_key = int(series_id) if series_id.isdigit() else series_id
            
            # 시리즈 이름은 데이터 내부에 없으므로, 대표 도서의 제목이나 폴더명을 기반으로 설정
            # (또는 첫 번째 책의 타이틀 등을 시리즈 이름으로 활용)
            book_title = book_data.get('title', '')
            
            # 도서 정보 필드 구성
            filtered_book = {
                'title': book_title,
                'link': book_data.get('link'),
                'author': book_data.get('author'),
                'pubDate': book_data.get('pubDate'),
                'description': book_data.get('description'),
                'isbn': book_data.get('isbn'),
                'isbn13': book_data.get('isbn13')
            }
            
            # 아직 딕셔너리에 등록되지 않은 시리즈라면 기본 구조 생성
            if series_id not in series_dict:
                series_dict[series_id] = {
                    'seriesId': series_id_key,
                    'seriesName': book_title,  # 임시로 대표 도서 제목을 시리즈 이름으로 지정
                    'books': []
                }
                
            # 해당 시리즈의 'books' 리스트에 도서 정보 추가
            series_dict[series_id]['books'].append(filtered_book)
            
        except Exception as e:
            # 파일 읽기나 파싱 중 에러 발생 시 건너뜀
            continue

    # 6. 병합된 시리즈 정보를 담은 새로운 JSON 파일(series.json) 생성
    output_path = Path('data/series.json')
    
    # 저장할 디렉토리가 없으면 생성
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # 딕셔너리 데이터를 JSON 파일로 저장 (한글 깨짐 방지 및 들여쓰기 적용)
    with output_path.open('w', encoding='utf-8') as f:
        json.dump(series_dict, f, ensure_ascii=False, indent=4)
        
    print(f"모든 시리즈 데이터가 {output_path.name} 파일로 병합되었습니다. ")

else:
    # 디렉토리가 존재하지 않을 경우 오류 메시지 출력
    print(f"파일이 존재하지 않습니다: {series_dir} ")