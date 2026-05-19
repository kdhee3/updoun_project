from .config import admin_id, admin_pw, max_attempts
from .login_manager import loginmanager
from .rankig_board import ranking_bord
from .updown_game import updowngame

class app:
    def __init___(self):
        self.login = loginmanager(admin_id, admin_pw, max_attempts)
        self.rankig_board = ranking_bord()

    def print_menu(self):
        print()
        print("1. 게임 시작")
        print("2. 랭킹 보기")
        print("3. 게임 종료")

    def input_menu(self):
        while True:
            try:
                menu = int(input("메뉴를 선택하세요: "))
                return menu  #선택한 메뉴의 숫자를 밖으로 돌려줌?
            except ValueError:
                print("숫자만 입력해주세요.")
            
    def run(self):
        if not self.login_manager.login():
            print ("로그인 다시 확인.")
            return #게임종료

        while True:
            self.print_menu()        #메뉴 프린트 보여주기
            menu = self.input_menu() #()의 의미 실행?

            if menu ==1 :
                game = updowngame()
                id, c = game.play()
                self.rankig_board.add_record(id, c)

            elif menu ==2 :
                self.rankig_board.show_ranking()

            elif menu ==3:
                print("프로그램을 종료합니다.")
                break
            else:
                print("잘못된 메뉴입니다.")