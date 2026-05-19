
class loginmanager:
    def __init__(self, username, password, max_attempts=3):
        self.correct_id=username
        self.current_pw = password
        self.max_attempts = max_attempts


    def login(self):
        for count in range(self.max_attempts):
            user_id = input ("id입력: ")
            user_pw = input("pw입력: ")
            if user_id == self.correct_id and user_pw == self.current_pw:
                print("로그인 되었습니다.")
                return True
            else:
                remaining = self.max_attempts-count-1
                print(f"틀렸습니다. 남은 횟수 {remaining}회")
                
        print(f"로그인 {self.max_attempts}회 실패로 프로그램을 종료합니다.")
        return False
    
