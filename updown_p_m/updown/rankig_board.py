class ranking_bord:
    def __init__(self):
        self.records = []

    def add_record(self, nickname, tries): #랭킹 기록할 내용
        record = {            
            "name": nickname,
            "tries": tries
        }

        self.records.append(record)
    
    def show_ranking(self):
        if len(self.records) == 0:
            print("등록된 기록이 없습니다.")
            return
        
        #sort 리스트 정력 key = 기준설정 / lambda는 각 항목을 뭐로 받을 지 정하는 코드?
        self.records.sort(key=lambda x:(x["tries"],x["name"]))

        print("----랭킹----")
        for i in range(min(3, len(self.records))):
            print(f"{i + 1}위 {self.records[i]['name']} {self.records[i]['tries']}회")
