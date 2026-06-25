import requests
from states import all_states
from lxml import html 
from rich import print
from curl_cffi import requests
import mysql.connector
import json

from db import Database

db = Database()

cookies = {
    'referrer': 'https://www.justia.com/?__cf_chl_tk=AszE80IPEj88aEI2Zb7EQZdPwG_THxyCySZTF7Y7UMk-1782280292-1.0.1.1-lAnYNso79xPZEbzkWj3zKPVnbZPHdJVm1EsIjjXcJBg',
    'cornell_lead': 'false',
    'SESSJUSTIA': '17mc41foh2ls48lifuohqjo500',
    'jtime': '1782280297',
    'marketing_referrer': 'https%3A%2F%2Fwww.justia.com%2F',
    'j_cookie_profiles_saved': '{}',
    'j_cookie_profiles_compare': '{}',
    'j_cookie_profiles_rv': '%7B%221558048%22%3A1782282610811%2C%221495723%22%3A1782282090792%2C%221528174%22%3A1782281350435%2C%221670963%22%3A1782280460347%7D',
    'marketing_sess': 'eyJpdiI6IlhcLzRRXC9RN2FyRWJDVUhGajdtWVNqZz09IiwidmFsdWUiOiJGb3Jia0paQllJb2xzVm5zYVJcL1RpOTdiQVwvMmlmYlZieXZqeXp3cWZtSnBYQ1pvTnRDemJNQUxrTWtEUXRiOHIiLCJtYWMiOiJhYzY0NmI4YmE0M2JjNTBiMTBjM2ZjYzMwNDE2YjRiZWIwZTI0ZTE5YmU4MTcyMTQ1ZTk4YzNlYmFmNjFkNjVjIn0%3D',
    'cf_clearance': '7aWRGZFPCekr8xrOEJSqDgdwSVLQqyWNpa1ut5nEcZc-1782297455-1.2.1.1-.wSDoN1AI592ns__AxiLMIFWHDsedojPSJqDYzDz7GdVcd9UMUbY0biuTV8RUW1cn69WXwnPsBbKfiqusX53RedBb8gxX3b6KykVU45AGyb7kpc928T4px.YDwz.8_uPmKS_YKOcBr23h8grpTqBgnCXr6_du9cQsU8v4SCk.vlAffMoOZqtaF__1Hv.RX5z7vSSmA0zt8.EuxA0cRibS4ZIisGLu5kzRYpTxwKr0RScjajd2fegYUhn.FPTwB89NTu.0_Ire6A_aNw0wjABTFVbojeIWZ815JgtsN3hhGFXS_7Zu3t.uLlqraesVdpheAFOKR1_rmYsJ7oKCYCibAmTmFRqyA8jAxv1x1Q1s.tci39QjeIegpMbeXo8Wtsj78gNLCvys._WmjTuGiJ9UOXKMj_vcSN2kYlXtzmgAWjffQscD309ifm9aX_Ygu4Z',
    'search_assistant_session': 'rzul9uFaEtU7go1ovT%2BSp5t2zgBVBvXnZuoKi3dOXFy0X1DupclTmgkH4YP1qzJ2zkuV%2FU9vFZYb9GRpZygwMw%3D%3D',
    'jll_history': '%7B%22ts%22%3A1782297202%2C%22cnt%22%3A10%7D',
    'jlisting_location': 'a%3A11%3A%7Bs%3A8%3A%22latitude%22%3Bs%3A11%3A%2235.37648100%22%3Bs%3A9%3A%22longitude%22%3Bs%3A12%3A%22-98.68286700%22%3Bs%3A4%3A%22city%22%3BN%3Bs%3A5%3A%22state%22%3Bs%3A2%3A%22OK%22%3Bs%3A9%3A%22statefull%22%3Bs%3A8%3A%22Oklahoma%22%3Bs%3A6%3A%22noloid%22%3BN%3Bs%3A8%3A%22state_id%22%3Bs%3A2%3A%2237%22%3Bs%3A9%3A%22mapstring%22%3Bs%3A8%3A%22Oklahoma%22%3Bs%3A14%3A%22state_friendly%22%3Bs%3A8%3A%22oklahoma%22%3Bs%3A13%3A%22practice_area%22%3Bs%3A15%3A%22personal-injury%22%3Bs%3A16%3A%22practice_area_id%22%3Bs%3A3%3A%22230%22%3B%7D',
    'f-jtime': '195',
    '__cf_bm': 'sRmngyGVKm5CFbdBReLc4skSbp6QBTPpnGQA95QcbbE-1782297989.5736897-1.0.1.1-M83OYIFOnC0kzmMTy7VX.2zKSBB19UB8iPqjcrtKCZDTT2xMsnUxLYpMAVIvIgqiXIdYFLiE2l48DzwZ8RdA.MpORSd9X.kICOtVCq2Kbqqj1w3FePw3cv3l.9tCnpax',
    'XSRF-TOKEN': 'eyJpdiI6IkF0UzE0OURTVTQ3OU5HQ1NaalliK0E9PSIsInZhbHVlIjoickdVOFNPY0JxVTdQSXNOSmVmcEM2eUE5VGdpdzFHMUFkckF6VG42QzV5T1wvRlZIXC9EakFZdUNHUUhPT2Vub2pMIiwibWFjIjoiNTUzMWYxZDFiMWNhNzU5MmVlMGNlMzkwM2RlN2FkNzU5MTdlZTM5Y2UwZDU3OGRiZjIyYTZjNTRiMzUwZjc4OCJ9',
    'jld_sess': 'eyJpdiI6IllIZHpSWllyTjJYK0RyNVVBVVJsNkE9PSIsInZhbHVlIjoiV0dGeDJZRU13NGo3SXV3aTZIUkt6OWJ0RUtUeXdXM3FwMktnQ2twbWVRVWRVMkNsQU9ORGpKdWdwNjZObWszaiIsIm1hYyI6IjFiMDdhMmU0NmU1N2QzNDIxYmQyZDQwMmMzOGNiYWEzNjYxOTIyMzI0ODNlNjljMjkyZTc5ZDM0YjEzYzI3YzkifQ%3D%3D',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=0, i',
    'referer': 'https://www.justia.com/lawyers/personal-injury/oklahoma',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-arch': '"x86"',
    'sec-ch-ua-bitness': '"64"',
    'sec-ch-ua-full-version': '"149.0.7827.155"',
    'sec-ch-ua-full-version-list': '"Google Chrome";v="149.0.7827.155", "Chromium";v="149.0.7827.155", "Not)A;Brand";v="24.0.0.0"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"19.0.0"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    # 'cookie': 'referrer=https://www.justia.com/?__cf_chl_tk=AszE80IPEj88aEI2Zb7EQZdPwG_THxyCySZTF7Y7UMk-1782280292-1.0.1.1-lAnYNso79xPZEbzkWj3zKPVnbZPHdJVm1EsIjjXcJBg; cornell_lead=false; SESSJUSTIA=17mc41foh2ls48lifuohqjo500; jtime=1782280297; marketing_referrer=https%3A%2F%2Fwww.justia.com%2F; j_cookie_profiles_saved={}; j_cookie_profiles_compare={}; j_cookie_profiles_rv=%7B%221558048%22%3A1782282610811%2C%221495723%22%3A1782282090792%2C%221528174%22%3A1782281350435%2C%221670963%22%3A1782280460347%7D; marketing_sess=eyJpdiI6IlhcLzRRXC9RN2FyRWJDVUhGajdtWVNqZz09IiwidmFsdWUiOiJGb3Jia0paQllJb2xzVm5zYVJcL1RpOTdiQVwvMmlmYlZieXZqeXp3cWZtSnBYQ1pvTnRDemJNQUxrTWtEUXRiOHIiLCJtYWMiOiJhYzY0NmI4YmE0M2JjNTBiMTBjM2ZjYzMwNDE2YjRiZWIwZTI0ZTE5YmU4MTcyMTQ1ZTk4YzNlYmFmNjFkNjVjIn0%3D; cf_clearance=7aWRGZFPCekr8xrOEJSqDgdwSVLQqyWNpa1ut5nEcZc-1782297455-1.2.1.1-.wSDoN1AI592ns__AxiLMIFWHDsedojPSJqDYzDz7GdVcd9UMUbY0biuTV8RUW1cn69WXwnPsBbKfiqusX53RedBb8gxX3b6KykVU45AGyb7kpc928T4px.YDwz.8_uPmKS_YKOcBr23h8grpTqBgnCXr6_du9cQsU8v4SCk.vlAffMoOZqtaF__1Hv.RX5z7vSSmA0zt8.EuxA0cRibS4ZIisGLu5kzRYpTxwKr0RScjajd2fegYUhn.FPTwB89NTu.0_Ire6A_aNw0wjABTFVbojeIWZ815JgtsN3hhGFXS_7Zu3t.uLlqraesVdpheAFOKR1_rmYsJ7oKCYCibAmTmFRqyA8jAxv1x1Q1s.tci39QjeIegpMbeXo8Wtsj78gNLCvys._WmjTuGiJ9UOXKMj_vcSN2kYlXtzmgAWjffQscD309ifm9aX_Ygu4Z; search_assistant_session=rzul9uFaEtU7go1ovT%2BSp5t2zgBVBvXnZuoKi3dOXFy0X1DupclTmgkH4YP1qzJ2zkuV%2FU9vFZYb9GRpZygwMw%3D%3D; jll_history=%7B%22ts%22%3A1782297202%2C%22cnt%22%3A10%7D; jlisting_location=a%3A11%3A%7Bs%3A8%3A%22latitude%22%3Bs%3A11%3A%2235.37648100%22%3Bs%3A9%3A%22longitude%22%3Bs%3A12%3A%22-98.68286700%22%3Bs%3A4%3A%22city%22%3BN%3Bs%3A5%3A%22state%22%3Bs%3A2%3A%22OK%22%3Bs%3A9%3A%22statefull%22%3Bs%3A8%3A%22Oklahoma%22%3Bs%3A6%3A%22noloid%22%3BN%3Bs%3A8%3A%22state_id%22%3Bs%3A2%3A%2237%22%3Bs%3A9%3A%22mapstring%22%3Bs%3A8%3A%22Oklahoma%22%3Bs%3A14%3A%22state_friendly%22%3Bs%3A8%3A%22oklahoma%22%3Bs%3A13%3A%22practice_area%22%3Bs%3A15%3A%22personal-injury%22%3Bs%3A16%3A%22practice_area_id%22%3Bs%3A3%3A%22230%22%3B%7D; f-jtime=195; __cf_bm=sRmngyGVKm5CFbdBReLc4skSbp6QBTPpnGQA95QcbbE-1782297989.5736897-1.0.1.1-M83OYIFOnC0kzmMTy7VX.2zKSBB19UB8iPqjcrtKCZDTT2xMsnUxLYpMAVIvIgqiXIdYFLiE2l48DzwZ8RdA.MpORSd9X.kICOtVCq2Kbqqj1w3FePw3cv3l.9tCnpax; XSRF-TOKEN=eyJpdiI6IkF0UzE0OURTVTQ3OU5HQ1NaalliK0E9PSIsInZhbHVlIjoickdVOFNPY0JxVTdQSXNOSmVmcEM2eUE5VGdpdzFHMUFkckF6VG42QzV5T1wvRlZIXC9EakFZdUNHUUhPT2Vub2pMIiwibWFjIjoiNTUzMWYxZDFiMWNhNzU5MmVlMGNlMzkwM2RlN2FkNzU5MTdlZTM5Y2UwZDU3OGRiZjIyYTZjNTRiMzUwZjc4OCJ9; jld_sess=eyJpdiI6IllIZHpSWllyTjJYK0RyNVVBVVJsNkE9PSIsInZhbHVlIjoiV0dGeDJZRU13NGo3SXV3aTZIUkt6OWJ0RUtUeXdXM3FwMktnQ2twbWVRVWRVMkNsQU9ORGpKdWdwNjZObWszaiIsIm1hYyI6IjFiMDdhMmU0NmU1N2QzNDIxYmQyZDQwMmMzOGNiYWEzNjYxOTIyMzI0ODNlNjljMjkyZTc5ZDM0YjEzYzI3YzkifQ%3D%3D',
}#'https://www.justia.com/lawyers/personal-injury/oklahoma/all-cities'


all_cities=set()
retries=3
for state in all_states:
    for retry in range(retries):
        response = requests.get(state, cookies=cookies, headers=headers,impersonate='chrome120')
        if response.status_code==200:
            state_name = state.rstrip("/").split("/")[-1]
            with open(f"states_page_saves/state_{state_name}.html",'wt',encoding='utf-8') as f:
                f.write(response.text)
                
            html_content=html.fromstring(response.text)
            cities=html_content.xpath("//div[@class='alphabet-listing']//ul//li/a/@href")
            for city in cities:
                final_cities=f"https://www.justia.com{city}"                
                if final_cities not in all_cities:
                    all_cities.add(final_cities)
                    # db.insert_cities(final_cities)
            break
print("Total Cities:", len(all_cities))
# print(all_cities)































# retries=3
# all_cities=[]
# for state in all_states:
#     for retey in range(retries):
#         response = requests.get(state, cookies=cookies, headers=headers,impersonate='chrome120')
#         print(response.status_code)

#         if response.status_code==200:
#             state_name = state.rstrip("/").split("/")[-1]

#             with open(f"states_page_saves/state_{state_name}.html",'wt',encoding='utf-8') as f:
#                 f.write(response.text)
                    
#             html_content=html.fromstring(response.text)
#             city_url=html_content.xpath("//div[@id='tab-cities']//li//a/@href")
                
#             for city in city_url:
#                 final_city = f"https://www.justia.com{city}"
#                 all_cities.append(final_city)
                
#             break
#             print(all_cities)
        
#         else:
#             print("check.........")
        
        
    


