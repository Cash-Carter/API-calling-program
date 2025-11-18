from abc_api_base import APIBase

BASE_URL = 'https://ll.thespacedevs.com/2.3.0/launches/'

class APILL2(APIBase):
    def __init__(self, params, timeout=10):
        super().__init__(BASE_URL, params, timeout)

    def call_api(self):
        self.__data = self.get_api()
        return self.status, self.message

    def __str__(self):
        data = self.__data
        # TODO
        
        return ret