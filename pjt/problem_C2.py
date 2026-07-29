import json  # JSON 파일을 처리하기 위한 라이브러리
from pathlib import Path  # 파일 경로를 처리하기 위한 라이브러리

# 카테고리별 도서 정보를 JSON 파일로 만들기
# 아래에 전체 코드 작성

# 파일 경로 설정
json_file = Path('data/books_2000.json')

# 1. pathlib 라이브러리의 Path 클래스를 이용하여, books_2000.json이 존재하는지 확인
if json_file.exists():
    # 2. 존재할 경우, 해당 파일을 열어 JSON 데이터를 읽고 Python dictionary로 변환
    with json_file.open('r', encoding='utf-8') as f:
        books_data = json.load(f)
    
    # 결과 예시 구조에 맞게 데이터를 담을 딕셔너리 초기화
    # 구조: { categoryId: { "name": categoryName, "books": [ {도서정보}, ... ] } }
    categories_dict = {}
    
    # 데이터가 리스트 형태인지, 혹은 딕셔너리 내부의 리스트 형태인지 확인하여 도서 목록 추출
    books_list = books_data if isinstance(books_data, list) else books_data.get('books', [])
    
    # 3. categoryId와 categoryName을 기준으로 도서 정보를 분류
    for book in books_list:
        category_id = str(book.get('categoryId'))
        category_name = book.get('categoryName')
        
        # 카테고리 ID나 이름이 없는 경우 예외 방지를 위해 건너뜀
        if not category_id or not category_name:
            continue
            
        filtered_book = {
            'title': book.get('title'),
            'author': book.get('author'),
            'publisher': book.get('publisher'),
            'pubDate': book.get('pubDate'),
            'isbn': book.get('isbn') or book.get('isbn13'),
            'price': book.get('price') or book.get('priceSales')
        }
        
        # 해당 categoryId가 아직 딕셔너리에 없다면 구조 생성
        if category_id not in categories_dict:
            categories_dict[category_id] = {
                'name': category_name,
                'books': []
            }
            
        # 해당 카테고리의 'books' 리스트에 도서 정보 추가
        categories_dict[category_id]['books'].append(filtered_book)
        
    # 4. 각 카테고리별로 도서 정보를 담은 새로운 JSON 파일(category_books.json) 생성
    output_path = Path('data/category_books.json')
    
    # 저장할 디렉토리가 없다면 생성
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # 딕셔너리 데이터를 JSON 파일로 저장 (한글 깨짐 방지 및 들여쓰기 적용)
    with output_path.open('w', encoding='utf-8') as f:
        json.dump(categories_dict, f, ensure_ascii=False, indent=4)
        
    print(f"JSON 파일이 생성되었습니다 : {output_path.name} ")

else:
    # 5. 존재하지 않을 경우, 적절한 오류 메시지 출력
    print(f"파일이 존재하지 않습니다: {json_file} ")