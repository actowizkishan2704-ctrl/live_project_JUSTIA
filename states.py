import requests
from curl_cffi import requests
from lxml import html
from rich import print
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
    'jll_history': '%7B%22ts%22%3A1782280402%2C%22cnt%22%3A17%7D',
    'f-jtime': '288',
    'marketing_sess': 'eyJpdiI6Ikl4eU5BM3MyVVFYaFBzb0JkTG1KaFE9PSIsInZhbHVlIjoiU2VcL2ZqM29hODFHTlwvWWJYVFVYZnp0YVVRWDRtOUpKVUZzcVNWOW9CdVwvblpMWUE2cWoxRVlHR2k4QjQ1cmRIOSIsIm1hYyI6IjAzNGQ2OWEwMDBjYjZiYTYzOGUwZDQ0M2E0YmY3M2Q5YjA0MTA5MWZkZDc1NjkzMzM1NWJhYjIyYWQyNjlkYzAifQ%3D%3D',
    'cf_clearance': '8YJXQ3aoZCrk..kS1PyitfaTeMGxW.7yCELuo6Xoxtg-1782283334-1.2.1.1-Kfxmra9qum.D9j.PaDexau5Jf_GNDtabt3g8fk37JbNAc2jbM2LQj.3QrGRUjjgFfLVGUNLM5.eeCzHzqKqiFJ2zBriE3P1ISj0WiWjIY.btshxd80riwDzefmxxrGhroiNc7JcZRQK_b3BFddK4GPkXOHCZrQFS3KkUQCWspEMDiMCCJWQkxB_LTHWiGZtZCyGjkxbFpGNrz..HNGpd6yKToqVRUE6_aEvbKTngYfBwC3lyiatl.AXgo3EVVkk8G9Fi7PhJxTWCXIwCx.pU3M9nSOWCDZvX2uwQXYCuzOnLqjAo0oEroxaW.2v_FREe3gEKuGRYmCh9g27VD1dry.fZ_IwvRJyJ1NYTcZZgzNNUxYRSC2klCTJ4Qae0SQEtS9OvdR._oS1d3m3tSsZ0Wn5KlvCMlfS7jteXLFTNae3ygv8IkABN3eHV8.NDp8P.',
    'jlisting_location': 'a%3A11%3A%7Bs%3A8%3A%22latitude%22%3Bs%3A11%3A%2232.60083100%22%3Bs%3A9%3A%22longitude%22%3Bs%3A12%3A%22-86.71633100%22%3Bs%3A4%3A%22city%22%3BN%3Bs%3A5%3A%22state%22%3Bs%3A2%3A%22AL%22%3Bs%3A9%3A%22statefull%22%3Bs%3A7%3A%22Alabama%22%3Bs%3A6%3A%22noloid%22%3BN%3Bs%3A8%3A%22state_id%22%3Bs%3A1%3A%221%22%3Bs%3A9%3A%22mapstring%22%3Bs%3A7%3A%22Alabama%22%3Bs%3A14%3A%22state_friendly%22%3Bs%3A7%3A%22alabama%22%3Bs%3A13%3A%22practice_area%22%3Bs%3A26%3A%22social-security-disability%22%3Bs%3A16%3A%22practice_area_id%22%3Bs%3A3%3A%22263%22%3B%7D',
    'search_assistant_session': 'eAoDkFgmAyxlikbgr2H1z%2B0ss1TGB7WWzOXn3YWLyJxdgZMbyTDK3%2FpA3bMPBVNjXJ19Om0W4XQ0HA04W%2BMCFg%3D%3D',
    'XSRF-TOKEN': 'eyJpdiI6IlJvUWF1V05zV2ZlNkl2ZDhnYXdUTVE9PSIsInZhbHVlIjoianBuQlRmNTNQUlFFYnZmSzBha0VxbFR1MzZQR2kyY20wSlNSMzR6V05hWjZjTGxmWFZyWnN5akFrcG1scWxYeSIsIm1hYyI6IjA5ZGE1MTg2NThiYjNmMmNmNDRkZTUzYTlhZTA4NDMyNGQ4N2VkYjQ4NDRhOTljZDAwYjkwMzgxMTY4NTA5MDkifQ%3D%3D',
    'jld_sess': 'eyJpdiI6ImdoSTd4UnB5S2RjQVBxSE93ckpKV2c9PSIsInZhbHVlIjoibFdZS09FeTh1RytYeFRiTjdhV3Z4ZUIyRmdjNndwY3lMdTFsTU9uN2t2NnlcL0U4ZllzZEM0dThkXC9zYTlpVWFKIiwibWFjIjoiNmE5ZjI3N2I0NmFjMWExNDQ2ZDIyMjUxYzc1Yzk5OTg4YzZjOWJiZTE5NWJmYjAwNjc0ZGUxM2FiOTk3MjNmMCJ9',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=0, i',
    'referer': 'https://www.justia.com/lawyers',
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
    # 'cookie': 'referrer=https://www.justia.com/?__cf_chl_tk=AszE80IPEj88aEI2Zb7EQZdPwG_THxyCySZTF7Y7UMk-1782280292-1.0.1.1-lAnYNso79xPZEbzkWj3zKPVnbZPHdJVm1EsIjjXcJBg; cornell_lead=false; SESSJUSTIA=17mc41foh2ls48lifuohqjo500; jtime=1782280297; marketing_referrer=https%3A%2F%2Fwww.justia.com%2F; j_cookie_profiles_saved={}; j_cookie_profiles_compare={}; j_cookie_profiles_rv=%7B%221558048%22%3A1782282610811%2C%221495723%22%3A1782282090792%2C%221528174%22%3A1782281350435%2C%221670963%22%3A1782280460347%7D; jll_history=%7B%22ts%22%3A1782280402%2C%22cnt%22%3A17%7D; f-jtime=288; marketing_sess=eyJpdiI6Ikl4eU5BM3MyVVFYaFBzb0JkTG1KaFE9PSIsInZhbHVlIjoiU2VcL2ZqM29hODFHTlwvWWJYVFVYZnp0YVVRWDRtOUpKVUZzcVNWOW9CdVwvblpMWUE2cWoxRVlHR2k4QjQ1cmRIOSIsIm1hYyI6IjAzNGQ2OWEwMDBjYjZiYTYzOGUwZDQ0M2E0YmY3M2Q5YjA0MTA5MWZkZDc1NjkzMzM1NWJhYjIyYWQyNjlkYzAifQ%3D%3D; cf_clearance=8YJXQ3aoZCrk..kS1PyitfaTeMGxW.7yCELuo6Xoxtg-1782283334-1.2.1.1-Kfxmra9qum.D9j.PaDexau5Jf_GNDtabt3g8fk37JbNAc2jbM2LQj.3QrGRUjjgFfLVGUNLM5.eeCzHzqKqiFJ2zBriE3P1ISj0WiWjIY.btshxd80riwDzefmxxrGhroiNc7JcZRQK_b3BFddK4GPkXOHCZrQFS3KkUQCWspEMDiMCCJWQkxB_LTHWiGZtZCyGjkxbFpGNrz..HNGpd6yKToqVRUE6_aEvbKTngYfBwC3lyiatl.AXgo3EVVkk8G9Fi7PhJxTWCXIwCx.pU3M9nSOWCDZvX2uwQXYCuzOnLqjAo0oEroxaW.2v_FREe3gEKuGRYmCh9g27VD1dry.fZ_IwvRJyJ1NYTcZZgzNNUxYRSC2klCTJ4Qae0SQEtS9OvdR._oS1d3m3tSsZ0Wn5KlvCMlfS7jteXLFTNae3ygv8IkABN3eHV8.NDp8P.; jlisting_location=a%3A11%3A%7Bs%3A8%3A%22latitude%22%3Bs%3A11%3A%2232.60083100%22%3Bs%3A9%3A%22longitude%22%3Bs%3A12%3A%22-86.71633100%22%3Bs%3A4%3A%22city%22%3BN%3Bs%3A5%3A%22state%22%3Bs%3A2%3A%22AL%22%3Bs%3A9%3A%22statefull%22%3Bs%3A7%3A%22Alabama%22%3Bs%3A6%3A%22noloid%22%3BN%3Bs%3A8%3A%22state_id%22%3Bs%3A1%3A%221%22%3Bs%3A9%3A%22mapstring%22%3Bs%3A7%3A%22Alabama%22%3Bs%3A14%3A%22state_friendly%22%3Bs%3A7%3A%22alabama%22%3Bs%3A13%3A%22practice_area%22%3Bs%3A26%3A%22social-security-disability%22%3Bs%3A16%3A%22practice_area_id%22%3Bs%3A3%3A%22263%22%3B%7D; search_assistant_session=eAoDkFgmAyxlikbgr2H1z%2B0ss1TGB7WWzOXn3YWLyJxdgZMbyTDK3%2FpA3bMPBVNjXJ19Om0W4XQ0HA04W%2BMCFg%3D%3D; XSRF-TOKEN=eyJpdiI6IlJvUWF1V05zV2ZlNkl2ZDhnYXdUTVE9PSIsInZhbHVlIjoianBuQlRmNTNQUlFFYnZmSzBha0VxbFR1MzZQR2kyY20wSlNSMzR6V05hWjZjTGxmWFZyWnN5akFrcG1scWxYeSIsIm1hYyI6IjA5ZGE1MTg2NThiYjNmMmNmNDRkZTUzYTlhZTA4NDMyNGQ4N2VkYjQ4NDRhOTljZDAwYjkwMzgxMTY4NTA5MDkifQ%3D%3D; jld_sess=eyJpdiI6ImdoSTd4UnB5S2RjQVBxSE93ckpKV2c9PSIsInZhbHVlIjoibFdZS09FeTh1RytYeFRiTjdhV3Z4ZUIyRmdjNndwY3lMdTFsTU9uN2t2NnlcL0U4ZllzZEM0dThkXC9zYTlpVWFKIiwibWFjIjoiNmE5ZjI3N2I0NmFjMWExNDQ2ZDIyMjUxYzc1Yzk5OTg4YzZjOWJiZTE5NWJmYjAwNjc0ZGUxM2FiOTk3MjNmMCJ9',
}

retires=3
all_states=[]
for retry in range(retires):
    response = requests.get('https://www.justia.com/lawyers/social-security-disability', cookies=cookies, headers=headers,impersonate='chrome120')
    if response.status_code==200:
      with open("main_page_save/content.html",'wt',encoding='utf-8') as f:
          f.write(response.text)
      print(response.status_code)
      html_content=html.fromstring(response.text)
      states=html_content.xpath("//div[@id='tab-states']//li//a/@href")
      for state in states:
          final_state = f"https://www.justia.com{state}/all-cities"
          print(final_state)
          all_states.append(final_state)
      break
#     db.insert_state(final_state)
# print(f"Total States Found: {len(all_states)}")
# db.close()
    


