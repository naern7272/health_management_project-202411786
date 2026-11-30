import json
import os
import statistics # <- 통계 관련 모듈

from openpyxl import load_workbook # <- 엑셀 파일 처리 모듈

from modules.health_db import (
    HealthInfo,
    HealthInfoManager as DBManager
) # <- db파일에서 HealthInfo, HealthInfoManager를 가져옴
  # HealthInfoManager를 DBManager로 이름을 변경해서 사용
  # info는 건강 정보를 담는 객체를 만들기 위해,
  # DBManager는 저장과 로드에 사용되서

  # 마지막 저장 정보를 기록할 파일 경로
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

LAST_SAVE_FILE = os.path.join(
    BASE_DIR,
    "last_save.json"
)


# 1. BMI 계산
def calc_bmi(height, weight):

    return round(weight / ((height / 100) ** 2), 2)


# 2. 비만도 판정
def classify_bmi(bmi):

    if bmi < 18.5:
        return "저체중"
    elif bmi < 23:
        return "정상"
    elif bmi < 25:
        return "과체중"
    elif bmi < 30:
        return "1단계 비만"
    elif bmi < 35:
        return "2단계 비만"
    else:
        return "3단계 비만"


# 3. 건강정보 관리 클래스
class HealthInfoManager:

    def __init__(self, db_manager=None):

        self.db = db_manager if db_manager is not None else DBManager()
        # dbmanager 가 None이면 DBManager()를 생성해서 연결 아니면 그대로 사용

    
    # 4. 다음 ID 생성
    def next_id(self):
        if not self.db.records:
            return "P0001"

        max_id = max(
            int(record.id[1:]) for record in self.db.records
        )

        return f"P{max_id + 1:04d}"

    # 5. 입력 데이터 검사
    def _validate_data(self, name, birth_year, gender, height, weight):

        name = str(name).strip()
        birth_year = int(birth_year)
        height = float(height)
        weight = float(weight)

        if not name:
            raise ValueError("이름을 입력하세요.")

        if birth_year <= 0:
            raise ValueError("출생연도를 올바르게 입력하세요.")

        if not str(gender).strip():
            raise ValueError("성별을 입력하세요.")

        if height <= 0 or weight <= 0:
            raise ValueError("키와 몸무게는 0보다 커야 합니다.")

        return name, birth_year, str(gender).strip(), height, weight

    # 6. 중복 검사
    def _is_duplicate(
        self, name, birth_year, gender, exclude_id=None
    ):

        for record in self.db.records: 

            if record.id == exclude_id: # <- 수정 파트에서 자신과 중복된다고 오류가 날수 있음을 방지
                continue

            if (
                record.name == name
                and record.birth_year == birth_year
                and record.gender == gender
            ):  # <- 이름, 출생연도, 성별이 모두 일치하면 중복으로 간주
                return True

        return False
    
    # 7. 데이터 저장
    def save_data(self, fmt, file_path=None):

        fmt = fmt.lower()

        # 실제 데이터 파일 저장
        result = self.db.save(fmt, file_path)

        # 실제 저장된 파일의 절대 경로 확인
        saved_path = os.path.abspath(
            self.db._get_file_path(fmt, file_path)
        )

        # 마지막 저장 형식과 경로 기록
        save_info = {
            "format": fmt,
            "file_path": saved_path
        }

        with open(LAST_SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(save_info, f, ensure_ascii=False, indent=4)

        return result


    # 8. 데이터 불러오기
    def load_data(self, fmt=None, file_path=None):

        # 형식이 지정되지 않았다면 마지막 저장 정보 확인
        if fmt is None:

            if not os.path.exists(LAST_SAVE_FILE):
                raise FileNotFoundError(
                    "마지막 저장 정보 파일이 없습니다."
                )

            with open(LAST_SAVE_FILE, "r", encoding="utf-8") as f:
                save_info = json.load(f)

            fmt = save_info["format"]
            file_path = save_info["file_path"]

        # 지정된 형식과 경로에 따라 데이터 불러오기
        return self.db.load(fmt, file_path)


    # 9. 신규 건강정보 등록    
    def add_record(self, name, birth_year, gender, height, weight):

        # 입력 데이터 검사
        name, birth_year, gender, height, weight = (
            self._validate_data(
                name,
                birth_year,
                gender,
                height,
                weight
            )
        )

        # 중복 검사
        if self._is_duplicate(name, birth_year, gender):
            raise ValueError("이미 등록된 건강정보입니다.")

        # BMI 계산
        bmi = calc_bmi(height, weight)

        # 비만도 판정
        status = classify_bmi(bmi)

        # 건강정보 객체 생성
        record = HealthInfo(
            self.next_id(),
            name,
            birth_year,
            gender,
            height,
            weight,
            bmi,
            status
        )

        # 데이터 목록에 추가
        self.db.records.append(record)

        return record

    # 10. 전체 건강정보 조회
    def get_records(self):

        return self.db.get_records()

    # 11. 건강정보 조회
    def search_records(self, keyword):

        keyword = str(keyword).strip() # <- 입력된 키워드 공백 제거

        results = []

        for record in self.db.records: # <- 저장된 db에있는 리스트를 반복

            if (
                keyword.lower() == record.name.lower() 
                or keyword.upper() == record.id.upper()
            ): # <- 일치 하는지 확인
                results.append(record.to_dict()) # <- 일치하면 results 리스트에 추가

        return results

    # 12. 건강정보 수정
    def update_record(
        self,
        record_id,
        name=None,
        birth_year=None,
        gender=None,
        height=None,
        weight=None
    ):

        # ID 문자열 정리
        record_id = str(record_id).strip().upper()

        record = None

        # 수정할 데이터 찾기
        for item in self.db.records:

            if item.id == record_id:
                record = item
                break

        if record is None:
            raise ValueError("수정할 데이터를 찾을 수 없습니다.")

        # 입력하지 않은 값은 기존 값 유지
        new_name = record.name if name is None else name

        new_birth_year = (
            record.birth_year if birth_year is None else birth_year
        )

        new_gender = record.gender if gender is None else gender

        new_height = record.height if height is None else height

        new_weight = record.weight if weight is None else weight

        # 수정 데이터 검사
        (
            new_name,
            new_birth_year,
            new_gender,
            new_height,
            new_weight
        ) = self._validate_data(
            new_name,
            new_birth_year,
            new_gender,
            new_height,
            new_weight
        )

        # 다른 데이터와 중복 검사
        if self._is_duplicate(
            new_name,
            new_birth_year,
            new_gender,
            exclude_id=record_id
        ):
            raise ValueError("다른 데이터와 중복됩니다.")

        # BMI 재계산
        new_bmi = calc_bmi(new_height, new_weight)

        # 비만도 재판정
        new_status = classify_bmi(new_bmi)

        # 기존 데이터 수정
        record.name = new_name
        record.birth_year = new_birth_year
        record.gender = new_gender
        record.height = new_height
        record.weight = new_weight
        record.bmi = new_bmi
        record.status = new_status

        return record

    # 13. 건강정보 삭제
    def delete_record(self, record_id):

        record_id = str(record_id).strip().upper()

        for index, record in enumerate(self.db.records): # <- 데이터 안에서 인덱스와 정보를 반복

            if record.id == record_id: # <- 데이터가 일치하면

                deleted_record = self.db.records.pop(index) # <- 리스트에서 삭제

                return deleted_record.to_dict()

        raise ValueError("삭제할 데이터를 찾을 수 없습니다.") # < 삭제할 데이터가 없으면 이걸 반환 raise = 고의로 오류를 발생

    # 14. 엑셀 파일에서 데이터 가져오기 (AI사용)
    def import_excel(self, file_path):

        workbook = load_workbook(
            file_path,
            read_only=True,
            data_only=True
        )

        worksheet = workbook.active # <- 현재 활성화된 엑셀 시트만 가져오기

        try:
            rows = worksheet.iter_rows(values_only=True) # <- iter_rows() = 엑셀의 데이터를 행단위로 읽어줌
                                                        # <- values_only=True = 셀의 값만 빼서 가져옴
            headers = next(rows, None) # <- next()를 사용해서 rows에서 행을 가져와 변수에 저장 만약 값이 없다면 none으로 대체

            if headers is None:
                raise ValueError("엑셀 파일에 데이터가 없습니다.") # <- 첫번째 행이 none일때 오류를 내며 반환

            new_headers = []

            for header in headers:

                if header is not None:
                    new_headers.append(str(header).strip()) # <- header에서 none이 없다면 공백 제거후 리스트로 입력

                else:
                    new_headers.append("") # <- 만약 none이라면 ""로 변환해서 입력

            required_columns = {
                "이름": ["이름", "name"],
                "출생연도": ["출생연도", "birth_year"],
                "성별": ["성별", "gender"],
                "키": ["키", "height"],
                "몸무게": ["몸무게", "weight"]
            } # <- 엑셀에서 열 제목에 우측 두가지중 하나가 있다면 딕셔너리에 들어가도록 설정 다르면 적용X

            column_indexes = {}

            for field, aliases in required_columns.items():

                for alias in aliases:

                    if alias in new_headers:
                        column_indexes[field] = new_headers.index(alias)
                        break

    # required_columns에서 딕셔너리로 이름과 ["이름", "name"]을 만든것을 alias는 키 aliases는 값으로 만든후
    # 엑셀의 열에 해당하는 키가 있다면 column_indexes에 저장

                if field not in column_indexes:
                    raise ValueError(
                        f"엑셀 파일에 '{field}' 열이 없습니다." # <- 만약 필요한 열중 하나이상이 없을시 오류를 내며 반환
                    )

            added_count = 0
            skipped_count = 0 # <- 정상적으로 입력된 횟수와 정상적이지 않아 건너뛰기된 횟수

            for row in rows: # <- 첫번째 행이 정상적으로 가져와졌다면, 이후 두번째 부터 마지막까지 반복

                if not row or all(value is None for value in row):
                    continue # <- 행이 모두 비어있다면 넘기기

                try:
                    values = {
                        field: row[index]
                        for field, index in column_indexes.items()
                    } # <- 행 안에 있는 값과 딕셔너리 안에 있는 자료형이 같다면 아래 self.add_record로 저장

                    self.add_record(
                        values["이름"],
                        values["출생연도"],
                        values["성별"],
                        values["키"],
                        values["몸무게"]
                    ) # <- 엑셀에서 가져온 데이터를 add_record()를 통해 검사하고 저장

                    added_count += 1 # <- 회원등록에 성공시 카운트 증가

                except (ValueError, TypeError, IndexError):
                    skipped_count += 1 # <- 오류 발생해도 프로그램을 종료하지 않고 카운트만 증가

            return {
                "added": added_count,
                "skipped": skipped_count # <- 두개의 카운트 반환
            }

        finally:
            workbook.close() # <- finally = try에서 오류가 발생했는지 여부와 관계없이 마지막에 실행, 엑셀 파일 닫기


    # 15. 건강정보 통계
    def get_statistics(self):

        records = self.db.records

        total_count = len(records)

        # BMI 판정별 인원수
        bmi_distribution = {
            "저체중": 0,
            "정상": 0,
            "과체중": 0,
            "1단계 비만": 0,
            "2단계 비만": 0,
            "3단계 비만": 0
        }

        for record in records:

            if record.status in bmi_distribution:
                bmi_distribution[record.status] += 1

        if total_count == 0:

            return {
                "total_count": 0,
                "average_height": 0,
                "average_weight": 0,
                "average_bmi": 0,
                "bmi_distribution": bmi_distribution
            }

        heights = [record.height for record in records]
        weights = [record.weight for record in records]
        bmis = [record.bmi for record in records]

        return {
            "total_count": total_count,
            "average_height": round(statistics.mean(heights), 2),
            "average_weight": round(statistics.mean(weights), 2),
            "average_bmi": round(statistics.mean(bmis), 2),
            "bmi_distribution": bmi_distribution
        }
