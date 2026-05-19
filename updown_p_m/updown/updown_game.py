import random


class updowngame:
    def __init__(self, start=1, end=100):
        self.end = end
        self.target = random.randint(start, end)
        self.tries = 0

    def input_number(self):
        while True:
            try:
                number = int(input("숫자를 입력하세요: "))
                return number
            except ValueError:
                print("숫자만 입력해주세요.")

    def hint(self, guess):
        if guess < self.target:
            print("더 높은 수")
        elif guess> self.target:
            print("더 낮은 수")

    def play(self):
        print(f"{self.start}부터 {self.end}사이의 숫자를 맞혀보세요.")

        while True:
            guess = self.input_number()
            self.tries+=1

            if guess == self.target:
                print(f"정답입니다. 시도횟수: {self.tries}회")
                nickname = input ("닉네임을 입력하세요: ")
                return nickname, self.tries
            
            self.give_hint(guess)
            self.give_extra_hint(guess)