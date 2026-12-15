class Student:
    def __init__(self, name: str, age: int, score: int) -> None:
        self.name = name
        self.age = age
        self.score = score

    @property
    def score(self) -> int:
        return self._score

    @score.setter
    def score(self, value: int) -> None:
        if not 0 <= value <= 100:
            raise ValueError("점수는 0부터 100 사이여야 합니다.")
        self._score = value

    def get_grade(self) -> str:
        if self.score >= 90:
            return "A"
        elif self.score >= 80:
            return "B"
        elif self.score >= 70:
            return "C"
        elif self.score >= 60:
            return "D"
        else:
            return "F"

    def show_info(self) -> None:
        print(f"이름: {self.name}, 나이: {self.age}, 점수: {self.score}, 등급: {self.get_grade()}")
        
