from abc import ABC, abstractmethod

class BaseLesson(ABC):
    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10

    def __init__(self, lesson_code: str, title: str):
        if not self.validate_lesson_code(lesson_code):
            raise ValueError("Mã bài học không hợp lệ! Phải gồm 10 ký tự và bắt đầu bằng LMS.")
        self.__lesson_code = lesson_code
        self._title = self._normalize_title(title)
        self.__duration_minutes = 0

    @property
    def lesson_code(self):
        return self.__lesson_code

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value: str):
        self._title = self._normalize_title(value)

    @property
    def duration_minutes(self):
        return self.__duration_minutes

    def set_duration(self, minutes: int):
        if minutes <= 0:
            raise ValueError("Thời lượng bài học không được nhỏ hơn hoặc bằng 0.")
        self.__duration_minutes = minutes

    def _normalize_title(self, title: str) -> str:
        return " ".join(title.strip().upper().split())

    @abstractmethod
    def calculate_completion_score(self):
        pass

    @abstractmethod
    def update_content(self, new_data: dict):
        pass

    @staticmethod
    def validate_lesson_code(lesson_code: str) -> bool:
        return isinstance(lesson_code, str) and len(lesson_code) == 10 and lesson_code.startswith("LMS")

    @classmethod
    def update_base_points(cls, new_points: int):
        cls.base_completion_points = new_points

    def __add__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes + other.duration_minutes

    def __lt__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes < other.duration_minutes


class VideoLesson(BaseLesson):
    def __init__(self, lesson_code: str, title: str):
        super().__init__(lesson_code, title)
        self.video_quality = "1080p"
        self.view_count = 0

    def play_video(self):
        self.view_count += 1

    def calculate_completion_score(self):
        return self.base_completion_points + (self.duration_minutes * 0.5)

    def update_content(self, new_data: dict):
        if "quality" in new_data: self.video_quality = new_data["quality"]
        if "title" in new_data: self.title = new_data["title"]


class CodingChallenge(BaseLesson):
    def __init__(self, lesson_code: str, title: str):
        super().__init__(lesson_code, title)
        self.number_of_testcases = 0
        self.difficulty_multiplier = 1.5

    def calculate_completion_score(self):
        return self.base_completion_points * self.number_of_testcases * self.difficulty_multiplier

    def update_content(self, new_data: dict):
        if "testcases" in new_data:
            if new_data["testcases"] <= 0: raise ValueError("Số lượng testcase không được <= 0.")
            self.number_of_testcases = new_data["testcases"]


class HybridAssessment(VideoLesson, CodingChallenge):
    def __init__(self, lesson_code: str, title: str):
        VideoLesson.__init__(self, lesson_code, title)
        CodingChallenge.__init__(self, lesson_code, title)

    def calculate_completion_score(self):
        video_score = VideoLesson.calculate_completion_score(self)
        coding_score = CodingChallenge.calculate_completion_score(self)
        return video_score + coding_score

    def update_content(self, new_data: dict):
        VideoLesson.update_content(self, new_data)
        CodingChallenge.update_content(self, new_data)


class AWSS3StorageService:
    def upload_lesson(self, lesson: BaseLesson):
        print("[Hệ thống AWS S3]: Đang khởi tạo luồng băng thông kết nối...")
        print(f"Đã upload bài học {lesson.lesson_code} thành công!")

class GoogleCloudStorageService:
    def upload_lesson(self, lesson: BaseLesson):
        print("[Hệ thống Google Cloud]: Đang bảo mật kết nối API...")
        print(f"Đã đồng bộ tài nguyên {lesson.lesson_code} lên Storage.")

def sync_to_cloud(cloud_service, lesson):
    if not hasattr(cloud_service, "upload_lesson"):
        raise AttributeError("Dịch vụ lưu trữ đám mây không hợp lệ hoặc chưa ký kết chứng chỉ API.")
    cloud_service.upload_lesson(lesson)

def main():
    lessons = []
    current_lesson = None

    while True:
        print("\n===== RIKKEI ACADEMY LMS SIMULATOR PRO =====")
        print("1. Khởi tạo bài học mới\n2. Xem thông tin & MRO\n3. Cập nhật nội dung\n4. Xem điểm thưởng\n5. So sánh thời lượng\n6. Đồng bộ Cloud\n7. Thoát")
        choice = input("Chọn chức năng (1-7): ")

        if choice == "1":
            type_choice = input("Chọn (1: Video, 2: Code, 3: Hybrid): ")
            code = input("Mã bài học: ")
            title = input("Tiêu đề: ")
            try:
                if type_choice == "1": current_lesson = VideoLesson(code, title)
                elif type_choice == "2": current_lesson = CodingChallenge(code, title)
                elif type_choice == "3": current_lesson = HybridAssessment(code, title)
                lessons.append(current_lesson)
                print("Khởi tạo thành công!")
            except Exception as e: print(f"Lỗi: {e}")

        elif choice == "2":
            if current_lesson:
                print(f"Loại: {type(current_lesson).__name__} | MRO: {[c.__name__ for c in type(current_lesson).__mro__]}")
        
        elif choice == "6":
            service = AWSS3StorageService() if input("1. AWS, 2. Google: ") == "1" else GoogleCloudStorageService()
            try: sync_to_cloud(service, current_lesson)
            except Exception as e: print(e)
            
        elif choice == "7": break

if __name__ == "__main__":
    main()