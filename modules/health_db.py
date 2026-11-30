import json
import csv
import pickle


# 관리할 데이터 항목
FIELDS = ["id", "name", "birth_year", "gender", "height", "weight", "bmi", "status"]

# 지원하는 파일 형식
FILE_FORMATS = ["json", "csv", "txt", "pkl"]

# 1. 건강정보 레코드 클래스
class HealthInfo:

    def __init__(self, id, name, birth_year, gender, height, weight, bmi, status):

        self.id = id
        self.name = name
        self.birth_year = birth_year
        self.gender = gender
        self.height = height
        self.weight = weight
        self.bmi = bmi
        self.status = status

    def to_dict(self):
        """객체를 딕셔너리로 변환"""

        return {
            "id": self.id,
            "name": self.name,
            "birth_year": self.birth_year,
            "gender": self.gender,
            "height": self.height,
            "weight": self.weight,
            "bmi": self.bmi,
            "status": self.status
        }

    @classmethod #<- 클래스 매소드를 이용해서 딕셔너리에있는 정보를 한번에 묶어 클래스로 변환
    def from_dict(cls, data):
        """딕셔너리를 객체로 변환"""

        return cls(
            id=data["id"],
            name=data["name"],
            birth_year=data["birth_year"],
            gender=data["gender"],
            height=data["height"],
            weight=data["weight"],
            bmi=data["bmi"],
            status=data["status"]
        )


# 2. 건강정보 데이터 관리자
class HealthInfoManager:

    def __init__(self, data_file="health_data"):

        self.records = []
        self.data_file = data_file

    # 3. 파일 경로 설정
    def _get_file_path(self, fmt, file_path=None):

        fmt = fmt.lower()

        if fmt not in FILE_FORMATS:
            raise ValueError(
                f"지원하지 않는 파일 형식입니다: {fmt}"
            )

        if file_path is None:
            file_path = f"{self.data_file}.{fmt}"

        return file_path

    # 4. 파일 저장
    def save(self, fmt, file_path=None):

        fmt = fmt.lower()
        path = self._get_file_path(fmt, file_path)

        data = [
            record.to_dict()
            for record in self.records
        ]

        try:

            if fmt == "json":

                with open(path, "w", encoding="utf-8") as f:
                    json.dump(
                        data,
                        f,
                        ensure_ascii=False,
                        indent=4
                    )

            elif fmt == "csv":

                with open(
                    path,
                    "w",
                    newline="",
                    encoding="utf-8-sig"
                ) as f:

                    writer = csv.DictWriter(
                        f,
                        fieldnames=FIELDS
                    )

                    writer.writeheader()
                    writer.writerows(data)

            elif fmt == "txt":
                with open(path, "w", encoding="utf-8") as f:
                    for record in data:
                        values = [str(record[field]) for field in FIELDS]
                        f.write(",".join(values) + "\n")

            elif fmt == "pkl":

                with open(path, "wb") as f:
                    pickle.dump(
                        data,
                        f,
                        protocol=pickle.HIGHEST_PROTOCOL
                    )

            return True

        except OSError as e:
            raise OSError(
                f"파일 저장 오류: {e}"
            ) from e

    # 5. 파일 불러오기 (LOAD)
    
    def load(self, fmt, file_path=None):

        fmt = fmt.lower()
        path = self._get_file_path(fmt, file_path)

        try:
            # 1. JSON 파일 불러오기
            if fmt == "json":
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)

            # 2. CSV 파일 불러오기
            elif fmt == "csv":
                with open(path, "r", newline="", encoding="utf-8-sig") as f:
                    reader = csv.DictReader(f)
                    data = list(reader)

            # 3. TXT 파일 불러오기
            elif fmt == "txt":
                data = []

                with open(path, "r", encoding="utf-8") as f:
                    for line in f:
                        if line.strip():
                            values = line.strip().split(",")

                            if len(values) != len(FIELDS):
                                raise ValueError("데이터 형식이 올바르지 않습니다.")

                            record = dict(zip(FIELDS, values))
                            data.append(record)

            # 4. PKL 파일 불러오기
            elif fmt == "pkl":
                with open(path, "rb") as f:
                    data = pickle.load(f)

            # 데이터가 리스트인지 확인
            if not isinstance(data, list):
                raise ValueError("데이터 형식이 올바르지 않습니다.")

            # 불러온 데이터를 HealthInfo 객체로 변환
            new_records = []

            for item in data:

                if not isinstance(item, dict):
                    raise ValueError("레코드 형식이 올바르지 않습니다.")

                # 숫자 데이터 형식 변환
                item["birth_year"] = int(item["birth_year"])
                item["height"] = float(item["height"])
                item["weight"] = float(item["weight"])
                item["bmi"] = float(item["bmi"])

                record = HealthInfo.from_dict(item)
                new_records.append(record)

            # 모든 데이터 변환이 성공한 경우에만 기존 데이터 교체
            self.records = new_records

            return True

        except FileNotFoundError as e:
            raise FileNotFoundError(f"파일을 찾을 수 없습니다: {path}") from e

        except (
            json.JSONDecodeError,
            csv.Error,
            pickle.UnpicklingError,
            UnicodeDecodeError,
            EOFError,
            KeyError,
            TypeError,
            ValueError,
            OverflowError
        ) as e:
            raise ValueError(f"파일 손상 또는 데이터 오류: {e}") from e

        except OSError as e:
            raise OSError(f"파일 읽기 오류: {e}") from e


    # 6. 전체 데이터 조회
    def get_records(self):

        return [
            record.to_dict()
            for record in self.records
        ]

