import requests

class UserClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    def get_user(self, user_id):
        resp = self.session.get(f"{self.base_url}/users/{user_id}")
        return resp




"""

# hz-test
def framework():
    while(True):
        cases=read_case_from_config()
        # case 之间的数据传递通过这个
        context=dict()
        for case in cases:
            k,v,success=case()
            # 记录每个 case 的执行情况
            context.append(k,v)

        # 生成报告



class TT:
"""


