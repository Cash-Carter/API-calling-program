from abc_api_base import APIBase

DEV_MODE = False

# documentation at https://ll.thespacedevs.com/docs/#/launches/launches_upcoming_list
BASE_URL_DEV = "https://lldev.thespacedevs.com/2.3.0/launches/upcoming/" # no rate limit
BASE_URL = "https://ll.thespacedevs.com/2.3.0/launches/upcoming/" # rate limited to 15 requests per hour

class APILL2(APIBase):
    def __init__(self, params, timeout=10):
        if DEV_MODE:
            super().__init__(BASE_URL_DEV, params, timeout)
        else:
            super().__init__(BASE_URL, params, timeout)


    def call_api(self):
        self.__data = self.get_api()
        return self.status, self.message


    def __str__(self):
        data = self.__data

        ret = "" # TODO: show a little more data
        for result in data["results"]:
            window_start = result["window_start"].split("T")
            window_start_date = window_start[0]
            window_start_time = window_start[1].strip("Z")
            ret += f"{result["name"]} launch window starts on {window_start_date} at {window_start_time}\n"
        
        return ret
